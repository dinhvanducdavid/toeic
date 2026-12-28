"""Writes the original Part 1, 2, 3 and 4 packs of every test to assets/packs/.

Test 1 is written out below, the others in test02_listening.py and so on.

Run: python3 tool/make_listening_packs.py
Scripts are read on the phone by its own voices. Speakers are a gender and an
accent: "W-US", "M-GB". A digit tells two people of one gender apart ("W2-GB").
"""
import json, pathlib, random
from collections import Counter

import test02_listening as two
import test03_listening as three
import test04_listening as four
import test05_listening as five

# (photo, skill, speaker, correct, [three distractors], explanation)
PART1 = [
("bicycle","photoPersonAction","M-US","A cyclist is riding past some benches.",["A bicycle is locked to a metal fence.","A cyclist is repairing one of the wheels.","Some benches are being painted green."],"Người đạp xe đi ngang hai chiếc ghế băng. Hàng rào, bánh xe và ghế đều có trong ảnh, nhưng không ai khoá xe, sửa bánh hay sơn ghế."),
("workers","photoPersonAction","W-GB","One of the workers is crouching near a window.",["The workers are climbing up a tall ladder.","One of the workers is taking off a safety helmet.","The workers are carrying a large pane of glass."],"Một người ngồi xổm cạnh cửa sổ, người kia đứng. Mũ bảo hộ đang được đội sẵn, không ai tháo ra (taking off)."),
("kitchen","photoObjectState","M-AU","Plates have been stacked on a shelf.",["A worker is putting on a white apron.","A chef is serving food to some diners.","Some lamps are being taken down."],"Have been stacked tả trạng thái: đĩa đang xếp chồng trên kệ. Putting on là đang mặc vào, còn người trong ảnh đã đeo tạp dề từ trước (is wearing)."),
("table","photoObjectState","W-US","Some condiments have been placed on a table.",["A tablecloth has been spread over a table.","A chair has been turned upside down.","A customer is paying for a meal."],"Condiments là đồ nêm như tương cà, tiêu. Mặt bàn gỗ để trần, không có khăn trải, và trong ảnh không có người."),
("boats","photoLocation","M-GB","Some buildings overlook the water.",["Some passengers are boarding a boat.","A boat is passing under a bridge.","Some fishing nets are being pulled in."],"Overlook là nhìn xuống, trông ra: nhà cửa trên đồi trông ra mặt nước. Trên thuyền không thấy ai và cũng không có cây cầu nào."),
("meeting","photoPersonAction","W-AU","Some people are gathered around a table.",["Some people are shaking hands across a desk.","A presenter is writing on a whiteboard.","A laptop is being put into a carrying case."],"Cả nhóm quây quanh bàn. Bàn tay và máy tính đều có trong ảnh, nhưng không ai bắt tay hay cất máy vào túi."),
]

# (skill, asker, answerer, question, correct, [two distractors], explanation)
PART2 = [
("respWhQuestion","W-US","M-GB","Who's leading the orientation session tomorrow?","Didn't you get the schedule?",["At nine in the morning.","It's on the third floor."],"Đáp gián tiếp bằng câu hỏi ngược: xem lịch là biết ai phụ trách. Hai câu kia trả lời When và Where."),
("respYesNo","M-US","W-AU","Did you remember to book a table for Friday's lunch?","The restaurant doesn't take reservations.",["It was delicious, thank you.","A round one would be better for eight people."],"Ngụ ý là chưa đặt, vì không đặt được. Câu có round one lừa bằng nghĩa cái bàn của table."),
("respStatement","W-GB","M-US","I can't get into the shared folder.","They changed the password this morning.",["Fold it in half and put it in an envelope.","We shared a taxi."],"Người đáp nêu nguyên nhân của sự cố. Fold và shared là bẫy lặp âm với folder và shared."),
("respTagOrNegative","M-AU","W-US","You've worked with Mr. Farrell before, haven't you?","Only by phone.",["It's always open before noon.","He'll be here at four."],"Bỏ phần đuôi: đã làm việc với ông ấy chưa? Có, nhưng chỉ qua điện thoại."),
("respSoundTrap","W-US","M-CA","Who left this umbrella by the door?","It's been there since yesterday.",["Turn left, not right.","It's supposed to rain later this afternoon."],"Người đáp không biết là của ai, chỉ biết nó ở đó từ hôm qua. Left đổi nghĩa thành bên trái, còn rain gợi liên tưởng đến ô."),
("respWhQuestion","M-GB","W-US","When will the new brochures be ready?","The printer's still waiting for our final approval.",["About two hundred copies.","Yes, I've read it from beginning to end already."],"Hỏi When nhưng đáp án không có mốc thời gian: chưa duyệt nên chưa in. Câu hỏi WH không trả lời bằng Yes."),
("respYesNo","W-AU","M-US","Is the elevator working again?","I just took the stairs.",["Yes, he works upstairs.","To the eighth floor, please."],"Đi thang bộ, tức là thang máy có lẽ vẫn hỏng. Câu bắt đầu bằng Yes lại nói về một người khác."),
("respSoundTrap","M-US","W-GB","When's the deadline for the grant application?","It was extended to the end of the month.",["Mr. Grant applied in May.","The line was very long when I got there."],"Extended: được gia hạn. Grant, applied và line đều lặp âm với câu hỏi."),
("respStatement","W-CA","M-AU","The coffee machine on this floor is out of order again.","I'll let maintenance know.",["I'd like to order two of them, please.","With milk and sugar."],"Nghe báo hỏng thì đề nghị xử lý. Out of order là hỏng, không liên quan đến gọi món."),
("respWhQuestion","M-US","W-US","Where should I put these sample cases?","Is there any room left in the storage closet?",["Just in case it rains.","I'd prefer the smaller sample to the one in blue."],"Gợi ý một chỗ dưới dạng câu hỏi. Just in case là bẫy lặp chữ case."),
("respTagOrNegative","W-GB","M-GB","Didn't we order more paper last week?","It's supposed to come this afternoon.",["The order of the speakers has been changed.","I read it in the paper."],"Có đặt rồi, chiều nay giao. Order và paper bị dùng lại với nghĩa khác: thứ tự và tờ báo."),
("respYesNo","M-CA","W-US","Are you going to the trade show in Osaka?","My flight leaves on Sunday.",["It showed a small profit.","I trade with them quite often."],"Có chuyến bay tức là có đi. Showed và trade chỉ lặp âm."),
("respSoundTrap","W-US","M-US","Would you rather drive to the site or take the train?","Whichever gets us there by ten.",["Yes, I'd love to.","The training lasts two and a half days."],"Câu hỏi lựa chọn không trả lời bằng Yes. Training là bẫy âm của train."),
("respWhQuestion","M-AU","W-GB","How often is this machine serviced?","There's a log taped to the side.",["The service was excellent.","It takes about an hour."],"Log là sổ ghi chép: nhìn vào đó sẽ biết. An hour trả lời How long, không phải How often."),
("respStatement","M-GB","W-AU","I thought the keynote speech was rather long.","Really? I could have listened for another hour.",["About six meters.","He's the one who has the keys to the office."],"Đáp lại bằng ý kiến trái ngược. Six meters trả lời độ dài đo được, keys là bẫy âm của keynote."),
("respYesNo","W-US","M-US","Has the shipment from Lisbon arrived yet?","Let me check with the loading dock.",["She arrived from Lisbon late last night.","By express mail, I think."],"Chưa biết nên đi hỏi. She không thể chỉ lô hàng, dù câu đó lặp lại arrived và Lisbon."),
("respTagOrNegative","M-US","W-CA","The lease doesn't expire until June, does it?","That's what the agreement says.",["At least twenty people.","No, I haven't met June."],"Xác nhận theo hợp đồng. At least nghe giống lease, còn June bị biến thành tên người."),
("respWhQuestion","W-GB","M-US","Which of these designs did the client prefer?","They've asked to see a few more.",["The sign by the entrance.","She's a very well-known fashion designer."],"Khách chưa ưng mẫu nào. Sign và designer là bẫy âm của designs."),
("respSoundTrap","M-CA","W-AU","How did the interview with the applicant go?","We've offered her the job.",["The view was spectacular.","By subway, I believe."],"Mời nhận việc nghĩa là phỏng vấn tốt. View nằm trong interview, By subway hiểu nhầm go là đi lại."),
("respStatement","W-US","M-GB","We should hire an extra cashier for the holidays.","Have you looked at this month's budget?",["I paid in cash.","It was a lovely holiday for the whole family."],"Ngụ ý không đủ tiền thuê thêm người. Cash và holiday là bẫy lặp âm."),
("respYesNo","W-AU","M-CA","Can you help me move this desk?","My back's been bothering me, actually.",["A very moving speech.","Yes, it was a great help."],"Từ chối khéo vì đau lưng. Yes nghe hợp tai nhưng vế sau nói về việc đã qua."),
("respTagOrNegative","W-US","M-AU","Shouldn't we turn off the projector?","There's another presentation at two.",["The project is nearly finished, I'm told.","Turn left at the corner."],"Không nên tắt vì sắp dùng tiếp. Project và turn là bẫy âm."),
("respWhQuestion","M-GB","W-US","Why was the budget meeting moved to Thursday?","Because Ms. Okada is away until then.",["In the main conference room.","We moved here last spring."],"Câu này trả lời thẳng bằng Because. Moved trong câu sai nghĩa là chuyển nhà hoặc trụ sở."),
("respSoundTrap","W-GB","M-US","Do you know whether the copier's been fixed?","I've just printed fifty pages.",["The weather should be fine.","Six copies, please."],"In được năm mươi trang tức là máy đã sửa xong. Whether nghe y như weather."),
("respWhQuestion","W-CA","M-US","What did you think of the new sales software?","I'm still getting used to it.",["It's on sale until Sunday.","About thirty dollars a month."],"Chưa quen nên chưa có ý kiến rõ ràng. On sale là bẫy lặp âm, thirty dollars trả lời How much."),
]

# (id, graphic or None, [(speaker, line)], [(skill, prompt, correct, [three], explanation[, position])])
PART3 = [
("c01",None,[
 ("W-US","Hi, this is Karen Holt from Linwood Dental. We ordered a new reception desk from you, and it was supposed to be delivered this morning."),
 ("M-GB","Let me look that up. Yes, it's on the truck, but the driver's been held up by an accident on the highway. He should reach you at around two."),
 ("W-US","The trouble is, we have patients from one o'clock on, and your team would have to carry it right through the waiting room."),
 ("M-GB","I see. We could bring it after you close instead. There's normally a fee for evening deliveries, but I'll waive it, since the delay is on our side."),
 ("W-US","That would be perfect. We lock up at six, so I'll stay a little late."),
],[
 ("listenGist","Why is the woman calling?","To ask about a late delivery",["To change the color of an order","To report that a desk is damaged","To make a dental appointment"],"It was supposed to be delivered this morning: hàng chưa tới. Nha khoa chỉ là nơi bà làm việc."),
 ("listenParaphrase","What problem does the woman mention?","Visitors will be present in the afternoon.",["The waiting room is being painted.","A doorway is too narrow for the desk.","The desk is larger than expected."],"Patients from one o'clock on được diễn đạt lại thành visitors ... in the afternoon."),
 ("listenParaphrase","What does the man offer to do?","Cancel an extra charge",["Send a second driver","Refund the price of the desk","Call when the truck arrives"],"Waive the fee: miễn phụ phí giao buổi tối."),
]),
("c02",None,[
 ("M-US","Mina, have you had a chance to look at the applications for the lab assistant position?"),
 ("W-AU","I have. There are forty-two of them, and about ten look strong. But I noticed something odd. None of the candidates mention the weekend shifts."),
 ("M-US","That's strange. It was in the description I wrote."),
 ("W-AU","I checked the Web site, and that paragraph's missing. I think it was cut when the page was updated."),
 ("M-US","Oh, no. So people may have applied without knowing. Well, we can't start interviews until that's sorted out."),
 ("W-AU","I could e-mail the ten strongest candidates today and ask whether weekends would be a problem."),
 ("M-US","Please do. And I'll get the posting corrected."),
],[
 ("listenGist","What are the speakers mainly discussing?","Filling an open position",["Updating laboratory equipment","Changing the opening hours","Training some new assistants"],"Applications for the lab assistant position: tuyển người cho vị trí đang trống."),
 ("listenDetail","What did the woman discover?","Some details were left out of a notice.",["A Web site had stopped working.","Some applications had arrived late.","A strong candidate had withdrawn."],"That paragraph's missing: tin tuyển dụng thiếu đoạn nói về ca cuối tuần."),
 ("listenDetail","What will the woman do today?","Contact some applicants",["Conduct several interviews","Rewrite a job description","Work an additional shift"],"I could e-mail the ten strongest candidates today, và người đàn ông đồng ý. Sửa tin đăng là việc của anh ấy."),
]),
("c03",None,[
 ("W-GB","Welcome to the Alder Hotel. May I have your name?"),
 ("M-CA","It's Victor Sandoval. I have a reservation for three nights. I'm a little early, I know."),
 ("W-GB","Let me see. Check-in starts at three, Mr. Sandoval, and your room is still being cleaned. But you're welcome to leave your bags with us."),
 ("M-CA","Thanks. The thing is, I have a video call with a client in twenty minutes."),
 ("W-GB","Our business lounge is just past the elevators. It's normally for members, but it's empty at this hour."),
 ("M-CA","Oh, that's very kind of you. And is there somewhere nearby to get lunch afterward?"),
 ("W-GB","The café on the corner is excellent. Here, take this card. If you show it to them, they'll take ten percent off."),
],[
 ("listenDetail","What is the man told about his room?","It is not ready yet.",["It has been upgraded.","It is on a high floor.","It was given to another guest."],"Your room is still being cleaned."),
 ("listenSpeakerIntent","Why does the woman say, \"it's empty at this hour\"?","To suggest that the man use a room",["To explain why a service has ended","To apologize for a lack of staff","To recommend a better time to visit"],"Ông cần chỗ gọi video. Phòng chờ vốn dành cho hội viên nhưng đang trống, tức là ông cứ dùng."),
 ("listenDetail","What does the woman give the man?","A discount card",["A map of the area","A luggage ticket","A lunch menu"],"Take this card ... they'll take ten percent off."),
]),
("c04",None,[
 ("W-US","Thanks for coming, both of you. The test group's comments on our new yogurt are in, and most people loved the flavor."),
 ("M-AU","That's a relief. What about the container?"),
 ("W-US","That's where we ran into difficulty. A third of them couldn't get the lid off without spilling something. Priya, you're in charge of packaging. What are our options?"),
 ("W2-GB","The simplest thing is a wider tab on the lid. Our supplier already makes one, so it wouldn't hold up the launch."),
 ("M-AU","Would it cost more?"),
 ("W2-GB","Slightly. Less than a cent per cup."),
 ("W-US","That's nothing compared with bad reviews. Could you get some samples by Monday?"),
 ("W2-GB","I'll call the supplier as soon as we're done here."),
],[
 ("listenGist","What are the speakers mainly discussing?","Feedback on a product",["The cost of an advertisement","The choice of a new supplier","The recipe for a new flavor"],"The test group's comments on our new yogurt."),
 ("listenParaphrase","What problem do the speakers mention?","A container is hard to open.",["A flavor was not popular.","A launch has been delayed.","A label contains a mistake."],"Couldn't get the lid off without spilling. Hương vị thì được khen, và thời điểm ra mắt không bị ảnh hưởng."),
 ("listenDetail","What will Priya most likely do next?","Contact a supplier",["Meet with a test group","Respond to some reviews","Calculate a new budget"],"I'll call the supplier as soon as we're done here."),
]),
("c05",None,[
 ("M-GB","Hello, I'm calling about the photography studio you have for rent on Vine Street. Is it still available?"),
 ("W-US","It is. It's six hundred dollars a month, and that includes electricity and heating."),
 ("M-GB","That's within my budget. My only concern is noise. I also record interviews, so I need somewhere quiet."),
 ("W-US","Well, there's a dance school upstairs. They have classes every evening from five."),
 ("M-GB","Hmm. I do most of my recording in the mornings, so I could probably live with that."),
 ("W-US","In that case, why don't you come and see it? I'm there on Wednesday at ten, and you could hear for yourself what it's like."),
 ("M-GB","Wednesday's good. Should I bring anything?"),
 ("W-US","Just some identification. If you like the place, we can fill in the paperwork right away."),
],[
 ("listenGist","What is the man calling about?","A space for rent",["A dance class","A job interview","A photography course"],"The photography studio you have for rent."),
 ("listenSpeakerIntent","What does the man mean when he says, \"I could probably live with that\"?","He finds a condition acceptable.",["He would like to move into the building.","He expects the monthly price to go down.","He is willing to change his working hours."],"Lớp nhảy chỉ học buổi tối, anh thu âm buổi sáng nên tiếng ồn chấp nhận được. Live with ở đây không phải là ở."),
 ("listenParaphrase","What does the woman tell the man to bring?","Proof of identity",["A deposit payment","Recording equipment","Samples of his work"],"Some identification được diễn đạt lại thành proof of identity."),
]),
("c06",None,[
 ("W-AU","Technical support, this is Joanne."),
 ("M-US","Hi, it's Derek in accounting. My laptop shut down in the middle of an update, and now it won't get past the log-in screen."),
 ("W-AU","You're the fourth person this morning. The update has a fault, and we've stopped sending it out. Don't worry, your files haven't been affected."),
 ("M-US","That's good to hear. How long will it take to fix? I'm presenting the quarterly figures at eleven."),
 ("W-AU","I need at least an hour per machine, and there are three ahead of you. But I've got a spare laptop here that I can lend you."),
 ("M-US","My slides are on the shared drive, so that would work."),
 ("W-AU","Great. Come down to the second floor and bring your ID badge. You'll need to sign for it."),
],[
 ("listenDetail","What caused the man's problem?","A faulty update",["A power failure","A forgotten password","A damaged cable"],"The update has a fault. Màn hình đăng nhập chỉ là chỗ máy bị kẹt, không phải do quên mật khẩu."),
 ("listenDetail","What does the man say he will do at eleven o'clock?","Give a presentation",["Meet with a client","Install some software","Pick up his computer"],"I'm presenting the quarterly figures at eleven."),
 ("listenInference","Why should the man go to the second floor?","To borrow some equipment",["To collect his missing files","To replace his ID badge","To wait for a repair"],"Cô cho mượn laptop dự phòng, anh xuống ký nhận. Thẻ ID chỉ để mang theo."),
]),
("c07",None,[
 ("M-AU","Good morning, Ms. Lefebvre. It's Adam from Tilden Farms. I wanted to let you know that we won't have any strawberries for you this week. The heavy rain has ruined most of them."),
 ("W-CA","Oh, that's a shame. I've got a strawberry tart on the menu all weekend."),
 ("M-AU","I'm really sorry. Our raspberries were under cover, so they're in great condition. I could send you the same quantity at the strawberry price."),
 ("W-CA","Raspberries usually cost more, don't they? That's generous. The pastry chef will have to adjust the recipe, but I think it would work."),
 ("M-AU","I'll put them on tomorrow's truck, then."),
 ("W-CA","Perfect. And I'd better have the menus reprinted before Friday."),
],[
 ("listenGist","Why is the man calling?","To report a shortage",["To confirm a payment","To introduce a new service","To apologize for a late truck"],"We won't have any strawberries for you this week."),
 ("listenInference","What does the man offer the woman?","A substitute at a reduced price",["A larger delivery next week","A new recipe for a dessert","Free transportation of goods"],"Mâm xôi thường đắt hơn nhưng được bán bằng giá dâu tây. Phải ghép lời của hai người."),
 ("listenParaphrase","What does the woman say she needs to do?","Change some printed materials",["Hire another pastry chef","Pay a visit to the farm","Close early on Friday"],"Have the menus reprinted. Menus được nói khái quát thành printed materials."),
]),
("c08",None,[
 ("M-US","Welcome to Harbor Point, Ms. Ellis. This is Owen, our site manager. He'll be showing you around."),
 ("W-GB","Nice to meet you, Owen. The building looks much further along than I'd imagined."),
 ("M2-AU","We're about three weeks ahead of schedule, thanks to the dry weather. The top two floors only need painting."),
 ("W-GB","That's wonderful. Would it be possible for us to move in before September, then?"),
 ("M-US","I'd rather not promise that. The city still has to inspect the elevators, and we can't hurry them."),
 ("M2-AU","Before we go up, you'll need one of these helmets. And please stay behind me on the stairs, since the railings aren't all in yet."),
 ("W-GB","Of course. Lead the way."),
],[
 ("listenParaphrase","What does Owen say about the project?","It is moving faster than planned.",["It will cost more than expected.","It requires additional workers.","It has been slowed by the weather."],"Three weeks ahead of schedule. Thời tiết khô ráo là lý do nhanh hơn, không phải chậm lại."),
 ("listenDetail","What could prevent the woman from moving in early?","An official inspection",["A shortage of paint","A change to the design","An unsigned contract"],"The city still has to inspect the elevators."),
 ("listenParaphrase","What is the woman asked to do?","Wear protective equipment",["Take the elevator","Sign a visitor list","Wait for a manager"],"You'll need one of these helmets. Helmet là protective equipment."),
]),
("c09",None,[
 ("W-US","Paolo, do you have the numbers for the podcast advertisements?"),
 ("M-CA","I do. We ran them for six weeks on three shows. Two of them brought in hardly any orders, but the cooking show accounted for almost a thousand."),
 ("W-US","A thousand? We sell garden tools."),
 ("M-CA","I was surprised, too. But the host grows her own vegetables and talks about it all the time. I think the listeners trust her."),
 ("W-US","So should we put the entire budget into that one show?"),
 ("M-CA","I'd be careful. It's a great result, but it's one show over six weeks. Let me look for two or three similar programs, and we can compare them in the spring."),
 ("W-US","Makes sense. Send me a list by Friday, and I'll take it to Ms. Grady."),
],[
 ("listenGist","What are the speakers mainly talking about?","The results of some advertising",["The guests on a cooking show","The design of a garden tool","The launch of a new podcast"],"The numbers for the podcast advertisements: quảng cáo trên podcast, không phải làm podcast."),
 ("listenSpeakerIntent","What does the woman imply when she says, \"We sell garden tools\"?","She did not expect a cooking show to be effective.",["She would like the company to sell kitchen products.","She thinks that the company should change its name.","She is describing the company to a new customer."],"Câu này đi sau A thousand? với giọng ngạc nhiên: đồ làm vườn mà bán chạy nhờ chương trình nấu ăn."),
 ("listenParaphrase","What does the man recommend?","Trying more programs",["Using the whole budget at once","Interviewing a show's host","Waiting for Ms. Grady's return"],"Look for two or three similar programs, and we can compare them. Dồn hết ngân sách là ý của người phụ nữ và anh không tán thành."),
]),
("c10",None,[
 ("M-GB","Excuse me. I rented this audio guide at the front desk, but it's stopped working. The screen's just gone dark."),
 ("W-US","I'm sorry about that. The batteries in the older ones don't last. Let me get you another. Which room had you reached?"),
 ("M-GB","I was in the ceramics gallery, about halfway through."),
 ("W-US","You can type in the number beside any object, so you won't have to start over."),
 ("M-GB","Oh, good. By the way, I heard there was a talk by one of the potters today."),
 ("W-US","There is, at three o'clock in the auditorium. It's free, but seats are limited, so I'd pick up a ticket now if I were you."),
 ("M-GB","Thanks. I'll do that before I go back in."),
],[
 ("listenInference","Where most likely are the speakers?","In a museum",["In an electronics store","At a movie theater","In a pottery studio"],"Audio guide, ceramics gallery và object: bảo tàng. Potters và auditorium là bẫy cho hai lựa chọn kia."),
 ("listenParaphrase","What was the problem with the man's device?","It had run out of power.",["It was in the wrong language.","It was too heavy to carry.","Its sound was not clear."],"The batteries in the older ones don't last."),
 ("listenDetail","What will the man most likely do next?","Get a ticket",["Return to the gallery","Ask for his money back","Speak with an artist"],"I'll do that before I go back in: lấy vé trước, quay lại phòng gốm sau."),
]),
("c11",("schedule","Copper Pan Cooking School: Saturday Workshops","9:30 A.M.   Knife Skills   Room 101\n11:00 A.M.   Fresh Pasta   Room 102\n1:30 P.M.   Sourdough Basics   Room 103\n3:00 P.M.   Cake Decorating   Room 104"),[
 ("W-GB","Thanks for calling the Copper Pan Cooking School. How can I help you?"),
 ("M-US","Hi. I've signed up for one of Saturday's workshops, but I've just found out that I have to work in the morning. I won't be free until one."),
 ("W-GB","I see. Which one are you registered for?"),
 ("M-US","The pasta one. Is there anything later in the day?"),
 ("W-GB","There are two in the afternoon. The one at three is full, I'm afraid, but I can put you in the other."),
 ("M-US","I've never tried that before, but why not? Is there a difference in price?"),
 ("W-GB","No, they're all the same. Just remember to bring an apron. We used to supply them, but we don't anymore."),
],[
 ("listenDetail","Why does the man need to change his booking?","He has to work.",["He will be out of town.","He chose the wrong class.","He has a medical appointment."],"I have to work in the morning."),
 ("listenGraphic","Look at the graphic. In which room will the man's workshop be held?","Room 103",["Room 101","Room 102","Room 104"],"Buổi chiều có hai lớp, lớp 3 giờ đã đầy, nên còn lớp 1:30 ở phòng 103. Phòng 102 là lớp cũ của anh.",2),
 ("listenDetail","What does the woman remind the man to bring?","An apron",["A receipt","A set of knives","Some ingredients"],"Just remember to bring an apron."),
]),
("c12",("price list","Banner Sizes","Small (60 × 150 cm)   $45\nMedium (80 × 200 cm)   $70\nLarge (100 × 250 cm)   $95\nExtra large (120 × 300 cm)   $130"),[
 ("M-AU","Hi, I'd like to order a banner for our booth at the career fair."),
 ("W-US","Sure. What size were you thinking of?"),
 ("M-AU","The largest one would be ideal, but the ceiling in the hall is low. Nothing over two and a half meters is allowed."),
 ("W-US","Then the next size down would just fit."),
 ("M-AU","Hmm, but we've set aside only eighty dollars. I'll take the biggest one we can afford."),
 ("W-US","That settles it, then. I can have it ready on Thursday. Do you have the artwork?"),
 ("M-AU","I'll e-mail it tonight. Could you check the colors before you print it? Last time, our logo came out more orange than red."),
 ("W-US","Of course. I'll send you a sample to approve first."),
],[
 ("listenParaphrase","What is the banner for?","A recruitment event",["A store opening","A sports competition","A charity dinner"],"Career fair là hội chợ việc làm, tức recruitment event."),
 ("listenGraphic","Look at the graphic. How much will the man pay for the banner?","$70",["$45","$95","$130"],"Ngân sách 80 đô và lấy cỡ lớn nhất trong tầm tiền, nên là cỡ Medium. Cỡ Large vừa trần nhà nhưng giá 95 đô.",1),
 ("listenDetail","What does the man say about a previous order?","A color was not right.",["It arrived too late.","It was the wrong size.","A logo was missing."],"Our logo came out more orange than red."),
]),
("c13",("building directory","Merritt Building","5th floor   Quill Publishing\n4th floor   Institute of Languages\n3rd floor   Lowell & Day Architects\n2nd floor   Baxter Insurance\n1st floor   Reception, Café"),[
 ("W-CA","Excuse me, I'm here to see Rachel Day at Lowell and Day, but the door to their office is locked."),
 ("M-GB","Ah, they swapped floors with the language institute last week. The directory in the lobby hasn't been updated yet."),
 ("W-CA","That explains it. I did wonder why there were so many textbooks in the window."),
 ("M-GB","You're not the first. I'm with the building management, and I've been sending people up all morning. The new signs are coming on Friday."),
 ("W-CA","Should I take the elevator?"),
 ("M-GB","It's being used by the movers at the moment. The stairs are just behind you."),
 ("W-CA","Thanks. I'd better call Ms. Day and tell her I'm running late."),
],[
 ("listenGraphic","Look at the graphic. On which floor is Ms. Day's office now?","The fourth floor",["The second floor","The third floor","The fifth floor"],"Bảng chưa cập nhật: công ty kiến trúc đã đổi tầng với viện ngôn ngữ, nên giờ ở tầng 4. Tầng 3 là chỗ cũ.",2),
 ("listenInference","Who most likely is the man?","A building employee",["A language teacher","An architect","A furniture mover"],"I'm with the building management."),
 ("listenDetail","What will the woman most likely do next?","Make a phone call",["Wait for an elevator","Come back on Friday","Go down to the lobby"],"I'd better call Ms. Day."),
]),
]

PART4 = [
("t01",None,[("W-US","Hello, Mr. Barrow. This is Simone at Fairway Optical. Your new glasses came in this morning, but when I checked them against your prescription, I found that the left lens wasn't quite right. I've already sent it back, and the lab has promised a replacement by Thursday. I know you're leaving for your trip on Friday, so I'll stay open until eight on Thursday evening in case you can't get here earlier. I'm sorry about this. To make up for it, I'd like to give you a second case at no charge. If you have any questions, just call me back at this number.")],[
 ("listenInference","Where does the speaker most likely work?","At an eyewear store",["At a travel agency","At a medical laboratory","At a luggage shop"],"Glasses, prescription và lens. Trip là chuyến đi của khách, lab là nơi làm tròng kính."),
 ("listenParaphrase","What problem does the speaker mention?","An item was made incorrectly.",["A payment has not arrived.","A prescription has expired.","A shipment has been lost."],"The left lens wasn't quite right."),
 ("listenParaphrase","What will the speaker do on Thursday?","Close later than usual",["Leave on a business trip","Deliver an order in person","Pay a visit to a laboratory"],"I'll stay open until eight on Thursday evening. Chuyến đi là của ông Barrow, vào thứ Sáu."),
]),
("t02",None,[("M-AU","Good afternoon, shoppers. In fifteen minutes, our kitchen department on the lower level will be giving a demonstration of the Verano pressure cooker. Chef Luca Moretti will prepare a complete dinner in just thirty minutes, and everyone who attends can taste the results. The cooker won't be in other stores until next month, but you can take one home today. We have only sixty. And if you're a member of our rewards program, remember that points are doubled until closing time this evening. You can sign up at any register.")],[
 ("listenDetail","What will happen in fifteen minutes?","A product will be demonstrated.",["The store will close for the day.","A sale for members will begin.","A chef will sign copies of a book."],"In fifteen minutes ... giving a demonstration of the Verano pressure cooker."),
 ("listenSpeakerIntent","What does the speaker imply when he says, \"We have only sixty\"?","Customers should act quickly.",["Seating at an event is limited.","A shipment was incomplete.","A product has sold poorly."],"Sixty chỉ số nồi có thể mua hôm nay, ngay sau câu you can take one home today. Không nói gì về chỗ ngồi."),
 ("listenDetail","What can members of the rewards program receive today?","Additional points",["A free kitchen tool","Free home delivery","An invitation to dinner"],"Points are doubled until closing time."),
]),
("t03",None,[("W-GB","Before we finish, I want to say something about our delivery times. As you know, customers in the north have been waiting up to nine days for their orders. That's because everything ships from a single warehouse in Bristol. So I'm pleased to tell you that we've signed an agreement to share a warehouse in Leeds, starting in March. We expect it to cut the wait to about three days. Now, this means that we'll have to divide our stock between two locations, and we've never done that before. I'd like each of you to list the ten products that northern customers order most. Please have those on my desk by Wednesday.")],[
 ("listenGist","What is the talk mainly about?","Getting orders to customers sooner",["Reducing the cost of packaging","Introducing a new line of products","Handling complaints from employees"],"Delivery times: rút từ chín ngày xuống khoảng ba ngày."),
 ("listenParaphrase","What will happen in March?","The company will start using another warehouse.",["The company's shipping prices will increase.","An agreement with a supplier will come to an end.","The company's main office will move to Leeds."],"Share a warehouse in Leeds, starting in March."),
 ("listenParaphrase","What are the listeners asked to do?","Identify popular products",["Get in touch with customers","Travel to another location","Count the items in stock"],"List the ten products that northern customers order most."),
]),
("t04",None,[("M-US","You're listening to Working Lives on Radio 88. My guest this evening is Ingrid Vance. For twenty years, she designed bridges for some of the largest engineering firms in the country. Then, at forty-five, she gave it all up to make violins. She now has a two-year waiting list, and one of her instruments was played at last month's National Music Awards. Ms. Vance says that the two careers have more in common than you might think, and in a moment she'll explain why. But first, if you'd like to put a question to her, send it through our app. We'll read out as many as we can in the second half of the show.")],[
 ("listenDetail","What does Ingrid Vance do now?","She makes instruments.",["She designs bridges.","She hosts a radio show.","She performs in concerts."],"She gave it all up to make violins. Thiết kế cầu là nghề cũ."),
 ("listenInference","What is suggested about Ms. Vance's work?","It is in high demand.",["It is done by a large team.","It is sold only online.","It is not very profitable."],"A two-year waiting list: khách phải chờ hai năm."),
 ("listenParaphrase","What are the listeners invited to do?","Submit some questions",["Enter a contest","Vote for an award","Buy concert tickets"],"If you'd like to put a question to her, send it through our app."),
]),
("t05",None,[("W-CA","Welcome aboard, everyone. I'm Nadine, and I'll be your guide on this morning's harbor cruise. We'll be out for about ninety minutes. We had planned to sail around Gull Island, but the wind has picked up, so the captain has decided to stay inside the harbor. The good news is that we'll pass much closer to the old lighthouse, which most tours never do. The upper deck has the best views, but please hold the rail when you're moving around. Oh, and if you brought a jacket, you'll want it. Hot drinks are available at the bar below, and they're included in the price of your ticket.")],[
 ("listenParaphrase","Why has the route been changed?","Because of weather conditions",["Because of a mechanical problem","Because an island is closed to visitors","Because the group is larger than usual"],"The wind has picked up: gió mạnh lên."),
 ("listenSpeakerIntent","Why does the speaker say, \"if you brought a jacket, you'll want it\"?","To warn the listeners that it will be cold",["To remind the listeners of a dress code","To ask the listeners to collect lost items","To encourage the listeners to buy clothing"],"Ngay trước đó nói về boong trên và gió mạnh, ngay sau là đồ uống nóng."),
 ("listenParaphrase","What is included in the price of a ticket?","Beverages",["A light meal","A photograph","A lighthouse tour"],"Hot drinks ... included in the price. Tàu chỉ đi ngang ngọn hải đăng."),
]),
("t06",None,[("M-GB","Thank you for calling Westbrook Water. We are aware that customers in the Hillside area have low water pressure this morning. A main pipe on Cedar Road was damaged during construction work, and our engineers are on site. We expect to restore normal service by four this afternoon. The water is safe to drink, so there's no need to boil it. If you live outside Hillside and are having a problem with your supply, please press one. For questions about your bill, press two, or visit our Web site, where you can also sign up to be told about future interruptions by text message.")],[
 ("listenDetail","What caused the problem in Hillside?","Construction work",["Freezing weather","An aging pump","A loss of electricity"],"A main pipe was damaged during construction work."),
 ("listenDetail","What does the speaker say about the water?","It is safe to drink.",["It should be boiled.","It may look cloudy.","It will be shut off at four."],"The water is safe to drink, so there's no need to boil it. Bốn giờ là lúc trở lại bình thường."),
 ("listenParaphrase","What can the listeners do on the Web site?","Register for alerts",["Report a leaking pipe","Follow an engineer's route","Apply for a refund"],"Sign up to be told about future interruptions by text message."),
]),
("t07",None,[("W-AU","Good morning, and welcome to your first day at Larkin's. I'm Beth, and I run the training program. You'll spend this week in the classroom and next week on the sales floor with an experienced colleague. I know that some of you have worked in shops for years. Well, I've been here for eleven, and I still take this course every spring. Our products change, and so do the questions that customers ask. Now, inside your folder you'll find a blue form for your uniform size. Please fill it in and leave it with me before lunch, because the order goes out at one o'clock.")],[
 ("listenInference","Who most likely are the listeners?","New salespeople",["Fashion designers","Regular customers","Training managers"],"Your first day và next week on the sales floor. Người quản lý đào tạo là Beth."),
 ("listenSpeakerIntent","Why does the speaker say, \"I still take this course every spring\"?","To stress that the training is useful for everyone",["To explain why she will be away in the spring","To ask for volunteers to help with a class","To admit that she finds the course difficult"],"Bà nói với những người đã có kinh nghiệm: làm mười một năm vẫn học lại, nên họ cũng cần."),
 ("listenParaphrase","What should the listeners do before lunch?","Submit a form",["Try on a uniform","Meet a colleague","Place an order"],"Fill it in and leave it with me before lunch. Việc đặt hàng do Beth lo lúc một giờ."),
]),
("t08",("program","Green Building Forum: Main Stage, Friday","9:00 A.M.   Dr. Alan Pryce\n10:30 A.M.   Mei-Ling Zhou\n1:00 P.M.   Sofia Marquez\n2:30 P.M.   Tom Abernathy"),[("M-US","Good morning, everyone, and welcome to the second day of the Green Building Forum. I have a few announcements. First, there's one change to today's program on the main stage. Our first speaker is stuck at the airport, so he and our second speaker have agreed to trade places. We're grateful to both of them for being so flexible. Next, several of you told us that the coffee ran out yesterday. We've doubled the order, and there's now a second table near the registration desk. Finally, please don't forget to hand in your name badge when you leave. We reuse the plastic holders every year, and last year fewer than half of them came back.")],[
 ("listenGraphic","Look at the graphic. When will Dr. Pryce speak?","At 10:30 A.M.",["At 9:00 A.M.","At 1:00 P.M.","At 2:30 P.M."],"Người thứ nhất và người thứ hai đổi chỗ, nên tiến sĩ Pryce chuyển từ 9:00 sang 10:30.",1),
 ("listenParaphrase","What was a problem on the previous day?","There were not enough refreshments.",["The registration line moved slowly.","One of the rooms was too small.","A microphone did not work."],"The coffee ran out yesterday. Coffee được nói thành refreshments."),
 ("listenParaphrase","What does the speaker ask the listeners to do when they leave?","Give back an item",["Complete a survey","Take a brochure","Sign a guest book"],"Hand in your name badge."),
]),
("t09",("bus map","Metro Transit: Downtown Routes","Route 12   City Hall\nRoute 18   Riverside Park\nRoute 25   University\nRoute 31   Airport"),[("W-GB","Attention, passengers. This is an update from Metro Transit. Because of this Saturday's marathon, several streets downtown will be closed between seven A.M. and two P.M. Most bus routes will be able to use other streets. The exception is our service to Riverside Park, where the race begins. It won't run at all until the roads reopen. If you're going to watch the start, we suggest taking the subway to Mill Station, which is a ten-minute walk away. Extra trains will run from five thirty in the morning. And one last point. Bicycles won't be allowed on any of our trains on Saturday, because we expect them to be very full.")],[
 ("listenGraphic","Look at the graphic. Which bus route will stop running for part of Saturday?","Route 18",["Route 12","Route 25","Route 31"],"Tuyến đi Riverside Park là Route 18. Các tuyến khác chỉ đi đường vòng.",1),
 ("listenDetail","What does the speaker recommend to people who want to watch the race?","Taking the subway",["Riding a bicycle","Parking at a station","Arriving after two o'clock"],"We suggest taking the subway to Mill Station. Xe đạp thì bị cấm mang lên tàu."),
 ("listenParaphrase","What does the speaker say about Saturday's trains?","They will probably be crowded.",["They will be free of charge.","They will start later than usual.","They will not stop at Mill Station."],"We expect them to be very full. Tàu tăng cường chạy từ 5:30, tức là sớm chứ không muộn."),
]),
("t10",("chart","Third-Quarter Sales (units)","Backpacks   4,200\nSuitcases   3,100\nHandbags   2,600\nWallets   1,900"),[("M-CA","Let's turn to the third-quarter figures. As you can see, backpacks are still our best seller, which is no surprise with students going back to school. The item to watch is the one just below. A year ago, it was at the bottom of this chart. Then we advertised it in an airline magazine, and sales have more than doubled. On the other hand, wallets are still falling. I've asked the design team for some fresh ideas, and they'll show us three new styles at next month's meeting. Please look at them with an open mind. One of them doesn't fold, and I'll admit that I didn't care for it at first. Now I use it every day.")],[
 ("listenGraphic","Look at the graphic. Which product was advertised in a magazine?","Suitcases",["Backpacks","Handbags","Wallets"],"The one just below, tức là dòng ngay dưới ba lô trong bảng.",1),
 ("listenParaphrase","What will happen next month?","Some designs will be presented.",["An advertising campaign will end.","A new store will be opened.","A product will be discontinued."],"They'll show us three new styles at next month's meeting."),
 ("listenSpeakerIntent","Why does the speaker say, \"Now I use it every day\"?","To encourage the listeners to accept a new idea",["To recommend one of the company's best sellers","To explain why some sales figures have fallen","To apologize for an earlier decision"],"Ông thừa nhận lúc đầu không thích rồi đổi ý, để mọi người xem mẫu mới với tinh thần cởi mở."),
]),
]

ACCENT = {"US": "en-US", "GB": "en-GB", "AU": "en-AU", "CA": "en-CA"}

def cast(ids):
    return {i: {"locale": ACCENT[i.split("-")[1]], "female": i[0] == "W"} for i in dict.fromkeys(ids)}

def spread(fixed, letters, seed):
    """A position per question: even over the letters, never three in a row."""
    rng = random.Random(seed)
    count = Counter(p for p in fixed if p is not None)
    pool = []
    for _ in range(fixed.count(None)):
        low = min(range(letters), key=lambda i: (count[i], rng.random()))
        count[low] += 1; pool.append(low)
    while True:
        rng.shuffle(pool)
        it = iter(pool)
        seq = [next(it) if p is None else p for p in fixed]
        if all(len(set(seq[i:i+3])) > 1 for i in range(len(seq) - 2)): return seq

def save(pack_id, title, stimuli, questions):
    pack = {"id": pack_id, "title": title, "author": "Nội dung gốc của ứng dụng",
            "notes": "Tự soạn theo dạng đề thật, đọc bằng giọng của điện thoại. "
                     "Độ khó chưa được hiệu chuẩn với đề thật.",
            "stimuli": stimuli, "questions": questions}
    out = pathlib.Path(__file__).parent.parent / "assets/packs" / (pack_id.replace("-", "_") + ".json")
    out.write_text(json.dumps(pack, ensure_ascii=False, indent=1) + "\n")
    print(pack_id, questions[0]["number"], questions[-1]["number"],
          dict(sorted(Counter(q["correct"] for q in questions).items())), end=" ")

def part1(data, test):
    photos = pathlib.Path(__file__).parent.parent / "assets/photos"
    items = [i for i in data if (photos / f"{i[0]}.jpg").exists()]
    if len(items) < len(data): print("THIẾU ẢNH:", {i[0] for i in data} - {i[0] for i in items})
    if not items: return
    stimuli, questions = [], []
    longest = 0
    for i, (item, pos) in enumerate(zip(items, spread([None] * len(items), 4, 3 + 10 * (test - 1)))):
        photo, skill, speaker, ok, bad, why = item
        spoken = list(bad); spoken.insert(pos, ok)
        longest += len(ok) > max(map(len, bad))
        stimuli.append({"id": f"photo{i+1}", "image": f"assets/photos/{photo}.jpg", "speakers": cast([speaker]),
                        "script": [{"speaker": speaker, "text": t, "isChoice": True, "choiceIndex": n, "pauseAfterMs": 700}
                                   for n, t in enumerate(spoken)]})
        questions.append({"number": 1 + i, "part": 1, "skill": skill, "stimulus": f"photo{i+1}",
                          "correct": pos, "explanation": why})
    save(f"part1-advanced-{test:02}", f"Part 1 · Mô tả ảnh · Bộ {test}", stimuli, questions)
    print(f"đáp án dài nhất: {longest}/{len(questions)}")

def part2(data, test):
    stimuli, questions = [], []
    longest = 0
    for i, (item, pos) in enumerate(zip(data, spread([None] * len(data), 3, 5 + 10 * (test - 1)))):
        skill, asker, answerer, question, ok, bad, why = item
        assert asker != answerer and len(bad) == 2
        spoken = list(bad); spoken.insert(pos, ok)
        longest += len(ok) > max(map(len, bad))
        sid = f"r{i+1:02}"
        stimuli.append({"id": sid, "speakers": cast([asker, answerer]), "script": [
            {"speaker": asker, "text": question, "pauseAfterMs": 900}] + [
            {"speaker": answerer, "text": t, "isChoice": True, "choiceIndex": n, "pauseAfterMs": 600}
            for n, t in enumerate(spoken)]})
        questions.append({"number": 7 + i, "part": 2, "skill": skill, "stimulus": sid,
                          "correct": pos, "explanation": why})
    save(f"part2-advanced-{test:02}", f"Part 2 · Hỏi đáp · Bộ {test}", stimuli, questions)
    print(f"đáp án dài nhất: {longest}/{len(questions)}")

def sets(pack_id, title, part, first, data, seed):
    flat = [q for _, _, _, qs in data for q in qs]
    seq = spread([q[5] if len(q) > 5 else None for q in flat], 4, seed)
    stimuli, questions, longest = [], [], 0
    for sid, graphic, script, qs in data:
        assert len(qs) == 3, sid
        text = " ".join(t for _, t in script)
        stimuli.append({"id": sid, "speakers": cast([s for s, _ in script]),
                        "script": [{"speaker": s, "text": t} for s, t in script],
                        **({"passages": [dict(zip(("kind", "heading", "body"), graphic))]} if graphic else {})})
        assert (graphic is not None) == any(q[0] == "listenGraphic" for q in qs), sid
        for q in qs:
            skill, prompt, ok, bad, why = q[:5]
            pos = seq[len(questions)]
            choices = list(bad); choices.insert(pos, ok)
            assert len(set(choices)) == 4, prompt
            if '"' in prompt:
                assert skill == "listenSpeakerIntent" and prompt.split('"')[1] in text, prompt
            longest += len(ok) > max(map(len, bad))
            questions.append({"number": first + len(questions), "part": part, "skill": skill, "stimulus": sid,
                              "prompt": prompt, "choices": choices, "correct": pos, "explanation": why})
    save(pack_id, title, stimuli, questions)
    words = [sum(len(t.split()) for _, t in s) for _, _, s, _ in data]
    print(f"đáp án dài nhất: {longest}/{len(questions)}, số từ mỗi bài: {min(words)}-{max(words)}")

for test, (p1, p2, p3, p4) in enumerate([(PART1, PART2, PART3, PART4)] + [
        (t.PART1, t.PART2, t.PART3, t.PART4) for t in (two, three, four, five)], 1):
    seed = 10 * (test - 1)
    part1(p1, test)
    part2(p2, test)
    sets(f"part3-advanced-{test:02}", f"Part 3 · Hội thoại · Bộ {test}", 3, 32, p3, 6 + seed)
    sets(f"part4-advanced-{test:02}", f"Part 4 · Bài nói · Bộ {test}", 4, 71, p4, 7 + seed)
