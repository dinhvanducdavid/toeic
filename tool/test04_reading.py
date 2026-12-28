"""Test 4, Reading: the words only. make_reading_packs.py builds the packs."""

SLOTS = ["[1]", "[2]", "[3]", "[4]"]
def slot(n, sentence, why):
    prompt = ("In which of the positions marked [1], [2], [3], and [4] does the "
              f"following sentence best belong?\n\"{sentence}\"")
    return ("readSentencePlacement", prompt, SLOTS[n-1], [s for i, s in enumerate(SLOTS) if i != n-1], why, n-1)


PART5 = [
 ("vocabCollocation","The new safety regulations will come into ------- on the first of July.","force",["power","strength","energy"],"Cụm cố định: come into force, bắt đầu có hiệu lực. Ba từ kia cùng nghĩa sức mạnh nhưng không đi với cụm này."),
 ("grammarWordForm","The board reacted ------- to the news that the merger had been approved.","favorably",["favorable","favorite","favor"],"Bổ nghĩa cho động từ reacted nên cần trạng từ. Favorite là được yêu thích nhất."),
 ("grammarConjunction","------- the rain stopped, the crew resumed work on the roof.","As soon as",["As well as","As far as","As though"],"Ngay khi mưa tạnh. As well as nối hai thành phần ngang hàng, as though nghĩa là như thể."),
 ("vocabCollocation","Sales of umbrellas ------- from month to month, depending on the weather.","fluctuate",["hesitate","circulate","migrate"],"Con số lên xuống thất thường: fluctuate. Circulate là lưu thông, migrate là di cư."),
 ("grammarTense","Mr. Abe ------- for the company for twenty years when he retired last spring.","had been working",["has been working","works","will have worked"],"Việc kéo dài đến một mốc trong quá khứ (when he retired) nên dùng quá khứ hoàn thành tiếp diễn."),
 ("grammarPreposition","Passengers must check in at least two hours prior ------- departure.","to",["of","from","than"],"Cụm cố định: prior to, trước khi. Than là bẫy vì nghĩa giống earlier than."),
 ("vocabCollocation","Because of a scheduling -------, the interview was moved to Thursday.","conflict",["argument","battle","quarrel"],"Scheduling conflict: trùng lịch. Ba từ kia là xung đột giữa người với người."),
 ("grammarPronoun","Applicants may submit their forms online or bring ------- to the office.","them",["it","theirs","themselves"],"Thay cho forms, số nhiều, làm tân ngữ của bring. Theirs phải chỉ đồ của người khác."),
 ("grammarWordForm","The ------- of the old bridge is expected to take at least six months.","restoration",["restored","restore","restorable"],"Sau the và trước of cần danh từ, làm chủ ngữ của is expected."),
 ("vocabCollocation","The speaker used simple examples to ------- her main points.","illustrate",["decorate","imitate","elevate"],"Illustrate a point: minh hoạ một ý. Decorate là trang trí, bẫy vì illustrate cũng có nghĩa vẽ tranh."),
 ("grammarTense","Unless the payment ------- by Friday, the order will be canceled.","is received",["will be received","received","receives"],"Sau unless không dùng will dù nói về tương lai. Tiền được nhận nên cần bị động."),
 ("grammarConjunction","The hotel has neither a swimming pool ------- a fitness center.","nor",["or","and","but"],"Cặp cố định: neither ... nor."),
 ("vocabCollocation","During the holiday season, the factory operates at full -------.","capacity",["ability","possibility","quality"],"At full capacity: hết công suất. Ability là khả năng của người."),
 ("grammarPreposition","Thanks to good weather, the repairs were completed ahead ------- schedule.","of",["to","from","by"],"Cụm cố định: ahead of schedule, sớm hơn kế hoạch."),
 ("grammarWordForm","The new machine is easy to use and requires very little -------.","maintenance",["maintain","maintained","maintainable"],"Very little cần một danh từ không đếm được theo sau."),
 ("vocabCollocation","The architect has been ------- with redesigning the main entrance.","entrusted",["imposed","demanded","obliged"],"Entrust someone with something: giao phó việc cho ai. Impose đi với on, oblige đi với to."),
 ("grammarTense","Rarely ------- such a positive response to a customer survey.","have we seen",["we have seen","we saw","seen we have"],"Trạng từ phủ định Rarely đứng đầu câu nên phải đảo trợ động từ lên trước chủ ngữ."),
 ("grammarConjunction","The first flight was delayed by an hour; -------, all of the passengers made their connections.","even so",["as a result","in addition","for example"],"Trễ một tiếng mà vẫn kịp nối chuyến: quan hệ tương phản. As a result chỉ kết quả thuận chiều."),
 ("vocabCollocation","Employees are encouraged to take ------- of the free language courses.","advantage",["benefit","profit","interest"],"Take advantage of: tận dụng. Benefit và profit dùng làm động từ thì đi với from."),
 ("grammarPreposition","The company specializes ------- equipment for dairy farms.","in",["on","at","for"],"Cụm cố định: specialize in."),
 ("grammarWordForm","Customers found the revised instructions far less ------- than the original ones.","confusing",["confused","confusion","confusedly"],"Bản hướng dẫn gây bối rối nên dùng đuôi -ing. Confused tả người đọc."),
 ("grammarPronoun","The company owns two factories, ------- of which is located near a port.","one",["both","all","many"],"Is số ít nên loại cả ba từ số nhiều. Both of which phải đi với are."),
 ("vocabCollocation","A signature is required to ------- that the package has been received.","confirm",["convince","persuade","remind"],"Confirm that: xác nhận. Ba từ kia cần một người làm tân ngữ trước that."),
 ("grammarTense","The manager had the old files ------- before the office moved.","shredded",["shredding","to shred","shreds"],"Have something done: nhờ hoặc cho người khác làm. Hồ sơ bị huỷ nên dùng quá khứ phân từ."),
 ("grammarConjunction","The device is small ------- to fit in a shirt pocket.","enough",["so","too","such"],"Tính từ + enough + to: đủ nhỏ để. Too phải đứng trước tính từ và mang nghĩa quá đến mức không thể."),
 ("grammarPreposition","Please respond to the invitation ------- the end of the week.","by",["until","since","among"],"Hạn chót cho một hành động làm một lần: by. Until dùng cho việc kéo dài liên tục đến lúc đó."),
 ("vocabCollocation","After the success of the campaign, Ms. Albrecht was ------- promoted to regional director.","promptly",["formerly","scarcely","loosely"],"Được thăng chức ngay: promptly. Formerly là trước kia, scarcely là hầu như không."),
 ("grammarWordForm","The trainees completed the course more ------- than we had expected.","quickly",["quick","quicker","quickness"],"Bổ nghĩa cho completed nên cần trạng từ. Đã có more nên không dùng quicker."),
 ("grammarTense","The contract ------- next month unless both parties agree to extend it.","will expire",["expired","had expired","expiring"],"Next month là tương lai, và vế unless ở hiện tại đơn."),
 ("vocabCollocation","The restaurant offers a ------- range of dishes for people with food allergies.","broad",["thick","distant","steep"],"Broad range: nhiều loại đa dạng, giống wide range. Ba từ kia không đi với range."),
]

PART6 = [
("p6a", [("e-mail", "Longer hours until April", """To: All Clients
From: Harlow & Dean Accountants
Date: February 3
Subject: Longer hours until April

To help you prepare for the tax deadline, our office ___(131)___ longer hours from February 10 to April 15. We will be open until 8:00 P.M. on weekdays and from 9:00 A.M. to 1:00 P.M. on Saturdays.

Appointments after 5:00 P.M. tend to fill up quickly. ___(132)___. You can do so by telephone or through our Web site.

Please bring last year's tax return and a record of any large purchases. If you are unsure ___(133)___ a document is needed, bring it anyway. It is far easier to set aside a paper that we do not need than to arrange a second ___(134)___.""")], [
 ("grammarTense","","will be keeping",["has been keeping","kept","to keep"],"Thư gửi ngày 3/2, giờ mới bắt đầu ngày 10/2 nên là tương lai. Keep longer hours: mở cửa lâu hơn."),
 ("textInsertSentence","","We therefore suggest that you reserve one soon",["Our office is located beside the main post office","The deadline for paying taxes has already passed","Several accountants have recently joined the firm"],"One là một buổi hẹn. Câu sau You can do so cũng cần một hành động đứng trước, tức là đặt chỗ."),
 ("grammarConjunction","","whether",["although","unless","because"],"Unsure whether: không chắc có cần hay không. Ba từ kia không mở đầu mệnh đề danh ngữ được."),
 ("vocabCollocation","","meeting",["crowd","audience","assembly"],"Arrange a second meeting: hẹn gặp thêm lần nữa. Ba từ kia đều chỉ một đám đông."),
]),
("p6b", [("article", "Tram 14 Is Back", """BRENFIELD (May 6)—After sitting in a shed for sixty-two years, Tram 14 is back on the rails. The city's last wooden tram carried its first passengers yesterday, ___(135)___ by a brass band and watched by several hundred people.

Volunteers spent nine years rebuilding it. Since no plans of the tram had survived, they had to rely ___(136)___ old photographs and the memories of a former driver, Alma Reyes. ___(137)___. "The seats are exactly as hard as I remember," she joked.

Tram 14 will run on Sundays from May to September. The fare will be the same as on any other tram, ___(138)___ the city hopes that many riders will choose to make a donation.""")], [
 ("grammarWordForm","","accompanied",["accompanying","accompany","accompaniment"],"Có by phía sau: chuyến tàu được dàn nhạc đi kèm nên dùng quá khứ phân từ, song song với watched by."),
 ("grammarPreposition","","on",["at","with","for"],"Cụm cố định: rely on."),
 ("textInsertSentence","","Now 91, she was the first to climb aboard yesterday",["The plans were found in a library last week","Tickets for the band's next concert are sold out","The shed has since been turned into apartments"],"She là bà Reyes vừa nhắc, và câu sau bà nhận xét về ghế nên phải vừa lên tàu. Bản vẽ thì không còn."),
 ("grammarConjunction","","though",["until","despite","in that"],"Vé bằng giá thường, tuy vậy mong khách quyên góp thêm. Despite không đi với mệnh đề."),
]),
("p6c", [("information", "Visiting Hartwell Dairy", """Hartwell Dairy welcomes visitors from Tuesday to Saturday. Tours begin at 10:00 A.M. and 2:00 P.M. and last ___(139)___ ninety minutes.

For reasons of hygiene, hats and shoe covers must be worn in the production area. ___(140)___. We also ask you to remove rings and watches before you enter.

Children are welcome but must be ___(141)___ by an adult at all times. Groups of more than ten should book at least one week ahead.

Each tour ends in our shop, where you can taste six of our cheeses. Several of them cannot be found ___(142)___ else.""")], [
 ("grammarWordForm","","approximately",["approximate","approximation","approximated"],"Đứng trước con số ninety để chỉ khoảng chừng nên cần trạng từ."),
 ("textInsertSentence","","Both are provided at the entrance free of charge",["The production area was built in 1988","Photographs may be purchased after the tour","Our cheeses have won several prizes abroad"],"Both chỉ hats và shoe covers, hai món vừa nhắc đến."),
 ("vocabCollocation","","supervised",["inspected","overlooked","directed"],"Trẻ phải có người lớn trông: supervised. Overlook là bỏ sót, bẫy vì trông giống oversee."),
 ("grammarPronoun","","anywhere",["nowhere","somewhere","everywhere"],"Câu đã có cannot nên dùng anywhere. Nowhere sẽ thành phủ định hai lần."),
]),
("p6d", [("letter", None, """Dear Mr. Salinas,

Thank you for writing to us about the noise from the construction site beside your hotel. We understand that a quiet night is essential to your business, and we regret that our work has ___(143)___ your guests.

From Monday, no machinery will be used before 8:30 A.M. ___(144)___, heavy trucks will enter through the gate on Mill Road rather than the one opposite your main entrance.

The loudest part of the work, drilling the foundations, should be finished by June 20. ___(145)___. After that date, however, most of the work will take place indoors.

If your guests continue to be troubled by noise, please call me directly. I would rather hear from you at once ___(146)___ read about it in an online review.

Sincerely,
Ottilie Sand, Site Manager""")], [
 ("vocabCollocation","","disturbed",["destroyed","dismissed","dissolved"],"Disturb guests: làm phiền khách, vì tiếng ồn. Dismiss là cho nghỉ việc hoặc gạt bỏ."),
 ("textCohesion","","In addition",["Otherwise","However","In short"],"Thêm một biện pháp giảm ồn nữa, cùng chiều với câu trước."),
 ("textInsertSentence","","We cannot make this stage any quieter, I am afraid",["The foundations were completed ahead of schedule","Your hotel has recently received excellent reviews","The gate on Mill Road has been closed for good"],"This stage là giai đoạn khoan móng. Câu sau có however, chuyển sang tin tốt hơn. Móng thì chưa xong."),
 ("grammarConjunction","","than",["then","as","or"],"Would rather A than B: thà A còn hơn B. Then chỉ giống về mặt chữ."),
]),
]

SINGLE = [
("p7a", [("text message chain", None, """Amara Lund (11:02 A.M.)
The caterers are here, but there's nowhere to put the food.

Jorge Pinto (11:03 A.M.)
I ordered six tables. Didn't they arrive?

Amara Lund (11:04 A.M.)
They did. They're all covered with name badges and brochures.

Jorge Pinto (11:06 A.M.)
How about the top of the piano? Nobody's going to play it.

Amara Lund (11:07 A.M.)
You can't be serious. It belongs to the museum!

Jorge Pinto (11:08 A.M.)
All right, all right. The café next door has some folding tables. I'm sure they'd lend us a couple.

Amara Lund (11:10 A.M.)
Good idea. I'll go and ask.

Jorge Pinto (11:11 A.M.)
Take them a few sandwiches as a thank-you.""")], [
 ("readScanning","What does Ms. Lund need?","A surface for some food",["More food for the guests","A list of guests' names","A person to play the piano"],"There's nowhere to put the food. Bàn có đủ sáu cái nhưng đã bày kín đồ khác."),
 ("readInference","At 11:07 A.M., what does Ms. Lund mean when she writes, \"You can't be serious\"?","She objects to a suggestion.",["She is amused by a story.","She thinks that an event is too formal.","She does not believe that some tables are missing."],"Ông Pinto bảo đặt đồ ăn lên đàn piano. Đàn là của bảo tàng nên cô phản đối."),
]),
("p7b", [("advertisement", "A Night at the Aquarium", """Have you ever wondered what sharks do after dark? On the first Friday of each month, up to thirty guests can spend the night beside our ocean tunnel.

Your ticket includes dinner, breakfast, a talk by a marine biologist, and the chance to help with the 6:00 A.M. feeding. We provide mats for the floor. Please bring your own sleeping bag and pillow.

For the sake of the animals, the tunnel lights are turned down at 10:00 P.M. but are never switched off.

Adults: $85
Children (minimum age six): $60

March and April are sold out. Tickets for May go on sale on March 15.""")], [
 ("readScanning","What are guests asked to bring?","Something to sleep in",["Food for the animals","A mat for the floor","A ticket for the parking area"],"Bring your own sleeping bag and pillow. Thảm lót thì thuỷ cung có sẵn."),
 ("readScanning","What is indicated about the ocean tunnel?","It is never completely dark.",["It is open every Friday night.","It is too narrow for thirty people.","It was built for young children."],"The lights are turned down but never switched off: chỉ vặn nhỏ, không tắt hẳn."),
]),
("p7c", [("notice", "Flu Vaccinations at Tamarack Systems", """A nurse from Lakeview Health will be in Room 114 on Tuesday, October 21, and Wednesday, October 22, from 8:00 A.M. to 3:00 P.M. to give free flu vaccinations to all employees.

The vaccination itself takes a minute, but you will be asked to sit quietly for fifteen minutes afterward. You do not need to use your lunch break. The time counts as work.

Please write your name on the sheet outside the room. If every space has been taken, add your name to the waiting list. A third day will be arranged if at least twenty people are on it.

Family members aged twelve or older may come on Wednesday after 1:00 P.M. The charge for them is $25.""")], [
 ("readInference","What is suggested about employees who are vaccinated?","They will be paid for the time it takes.",["They must come during their lunch break.","They will be charged a fee of $25.","They have to bring a letter from a doctor."],"The time counts as work. 25 đô là tiền thu của người nhà."),
 ("readScanning","What could cause a third day to be added?","A long waiting list",["The absence of a nurse","A request from a relative","The closing of a room"],"If at least twenty people are on it, it là waiting list."),
]),
("p7d", [("e-mail", "Your talk on September 18", """To: Imogen Clarke
From: Pavel Novotny, Science Museum Events
Date: September 9
Subject: Your talk on September 18

Dear Dr. Clarke,

All 120 seats for your talk were taken within two days. That has never happened with a talk on mushrooms, or indeed on anything else. We would therefore like to move you from the Lecture Room to the Dome Theater, which holds 300.

The Dome has one drawback. Its screen is curved, so straight lines look bent. If your slides contain graphs or maps, they may be hard to read. Our technician could show you how they would look on any afternoon this week.

If you would rather keep to the original room, you could perhaps repeat the talk on the following evening instead. Please let me know by Friday, as we would like to release more tickets over the weekend.

Pavel Novotny""")], [
 ("readPurpose","What is the main purpose of the e-mail?","To suggest a change of location",["To request a copy of some slides","To cancel a talk that is not popular","To thank a speaker for a recent lecture"],"We would like to move you from the Lecture Room to the Dome Theater."),
 ("readScanning","What problem with the Dome Theater is mentioned?","Some images may look distorted.",["The seats are uncomfortable.","The sound is hard to control.","It is too large for the audience expected."],"Màn hình cong nên đường thẳng trông bị cong."),
]),
("p7e", [("Web page", "Ridgeway Storage: Your Questions", """How much space do I need? A small unit holds the contents of a one-bedroom apartment. If you find that you have rented more space than you need, you may change to another unit at any time, and we will adjust your bill from that day.

When can I get in? Your gate code works from 6:00 A.M. to 11:00 P.M. daily. After three months with us, you may apply for a night pass.

What may I not store? Food, plants, paint, and anything alive. Batteries must be removed from vehicles and tools.

Is my property insured? The building is. Your belongings are not. Before we hand over the key, you must either show us your own insurance or buy ours, which starts at $6 per month.

What if I forget to pay? We will send you a reminder after five days. After thirty days, your code will stop working until the bill is settled.""")], [
 ("readScanning","What is indicated about customers whose units are too large?","They can switch to a smaller one.",["They must wait until the end of the month.","They will receive a night pass.","They have to pay an additional charge."],"You may change to another unit at any time, và tiền được tính lại từ ngày đó."),
 ("readScanning","What must customers do before they receive a key?","Insure their belongings",["Remove their batteries","Rent a unit for three months","Pay a month in advance"],"Phải đưa giấy bảo hiểm của mình hoặc mua của công ty. Tháo pin chỉ áp dụng với xe và dụng cụ."),
 ("readInference","What will most likely happen if a bill is not paid for more than a month?","The customer will be unable to enter.",["The customer will be charged a late fee.","The unit will be cleaned out.","The belongings will be sold."],"After thirty days, your code will stop working: mã cổng hết tác dụng."),
]),
("p7f", [("article", "Going Down in the World", """ALTHEIM (August 20)—When the ski resort of Altheim replaced its cable cars last year, it expected to pay someone to take away the 84 old cabins. Instead, it was paid. Carpenter Jonas Reuter bought them for $100 apiece and has been selling them ever since as garden offices, saunas, and even a chicken house.

Reuter had wanted just one, for his daughters to play in. "But the resort would sell all of them or none," he says. With 83 cabins filling a neighbor's field, he posted a photograph online. Within a week, he had four hundred messages and a business that he had never planned.

Each cabin takes about two weeks to convert. The price, from $3,500, covers insulation, wiring, and a new floor. Reuter leaves the scratches on the windows, however. "People ask me to," he says. "They want to know that someone was in there, freezing in ski boots."

Altheim's cabins ran out in May. Reuter now buys from resorts in four countries and employs six people. His daughters, meanwhile, are still waiting for theirs.""")], [
 ("readScanning","Why did Mr. Reuter buy so many cabins?","The resort refused to sell just one.",["He was planning to open a business.","He had received orders from customers.","His neighbor offered him a field."],"The resort would sell all of them or none. Việc kinh doanh chỉ đến sau đó, never planned."),
 ("readVocabInContext","In the article, the word \"covers\" in paragraph 3 is closest in meaning to","includes",["hides","protects","reports"],"The price covers insulation, wiring: giá đã gồm. Hides và protects là nghĩa che phủ."),
 ("readInference","What is suggested about Mr. Reuter's daughters?","They have not been given a cabin yet.",["They work for their father's company.","They took a photograph of the cabins.","They are no longer interested in skiing."],"Still waiting for theirs, theirs là chiếc cabin mà ông định mua cho hai con lúc đầu."),
]),
("p7g", [("letter", None, """Dear Ms. Quist,

Thank you for the detailed letter that you left at our reception desk on May 2. We read every comment that we receive, but few guests take the trouble to draw us a diagram. — [1] —.

You pointed out that the reading lamps in our rooms are placed so that a guest who reads keeps the other one awake. Our electrician tried your idea in Room 12, and the guests who stayed there last week described the lighting as perfect. We will therefore move the lamps in all 46 rooms before the summer. — [2] —.

You also mentioned breakfast. — [3] —. I am sorry to say that we cannot open the kitchen before 6:30 A.M., as our cook lives an hour away. We can, however, leave a tray outside the door of any guest who asks the evening before.

To thank you, we would like to offer you two nights in Room 12. — [4] —. The offer is valid until the end of next year, and you need only mention this letter when you book. We hope that you will bring a book.

With kind regards,
Mateo Ferrante
Hotel Miramar""")], [
 ("readPurpose","Why was the letter written?","To respond to a guest's suggestions",["To apologize for an error in a bill","To advertise a newly built hotel","To invite a guest to an official opening"],"Cảm ơn góp ý về đèn và bữa sáng, rồi báo khách sạn làm được gì."),
 ("readInference","What is suggested about the new position of the lamps?","It was tested before it was adopted.",["It was chosen by the hotel's electrician.","It has already been used in 46 rooms.","It was suggested by several guests."],"Thử ở Room 12 trước, khách khen rồi mới định đổi cả 46 phòng."),
 slot(3,"You wished that it could be served earlier for those with a train to catch.","It là bữa sáng, vừa nhắc ngay trước vị trí [3]. Câu sau trả lời đúng chuyện giờ giấc: không mở bếp trước 6:30 được."),
]),
("p7h", [("online chat discussion", None, """Renske Smit (9:30 A.M.)
We have a problem with the new tea. The label on the mint boxes says that it contains caffeine. It doesn't.

Idris Kamara (9:31 A.M.)
How many boxes are we talking about?

Renske Smit (9:32 A.M.)
Two thousand. They're due at the Fairmont stores on Thursday, and the printer needs a week to make new ones.

Pilar Montes (9:36 A.M.)
We could put a sticker over the line. We did that with the soup a few years ago.

Renske Smit (9:37 A.M.)
I remember. It took four people two days.

Pilar Montes (9:38 A.M.)
We have two days.

Idris Kamara (9:40 A.M.)
True. And I can lend you a few people from packing.

Renske Smit (9:41 A.M.)
Wonderful. Where would we get the stickers, though?

Pilar Montes (9:42 A.M.)
The machine in the mail room can print them. I just need to know exactly what they should say.

Idris Kamara (9:44 A.M.)
"Naturally free of caffeine," I suppose. But I'd check that with the legal team first.

Renske Smit (9:45 A.M.)
I'll call them now. Pilar, hold off until you hear from me.""")], [
 ("readScanning","What is wrong with the boxes?","They show incorrect information.",["They are the wrong size.","They were sent to the wrong stores.","They contain the wrong kind of tea."],"Nhãn ghi có caffeine trong khi trà bạc hà không có."),
 ("readInference","At 9:38 A.M., what does Ms. Montes imply when she writes, \"We have two days\"?","A method could still work.",["A deadline should be extended.","A delivery has been postponed.","A task will take longer than expected."],"Lần trước dán nhãn mất hai ngày, mà từ giờ đến thứ Năm vẫn còn hai ngày."),
 ("readScanning","What does Mr. Kamara offer to provide?","Some additional workers",["A printing machine","A sample of a label","Some soup for the staff"],"I can lend you a few people from packing."),
 ("readScanning","What will Ms. Smit most likely do next?","Contact the legal team",["Print some stickers","Visit the Fairmont stores","Repack the tea"],"I'll call them now, them là legal team. In nhãn là việc của Pilar, và phải chờ."),
]),
("p7i", [("article", "No Hurry Here", """Supermarkets spend fortunes on making their checkouts faster. Last spring, the manager of a Bellweather store in Carrow did the opposite. Femke Drost put up a sign above one of her twelve checkouts: Slow Lane. No Hurry Here. — [1] —.

The idea came from the cashiers. They had noticed that certain customers, many of them elderly, came in every day for just one or two items. — [2] —. "They weren't short of milk," says Drost. "They were short of conversation." In the Slow Lane, cashiers are told to ignore the clock, and a chair is provided for anyone who needs it.

Head office was skeptical. It judges each store by the number of items that are scanned per minute, and by that yardstick, Drost's figures were bound to suffer. They did. — [3] —. Yet sales rose by 6 percent in the first three months, and not one cashier resigned. Head office has since introduced the lane in thirty other stores and is looking for a new way to measure success.

Not everyone is convinced. A rival chain points out that its self-service machines save customers an average of four minutes per visit. — [4] —. Drost does not argue. "Some people want those four minutes back," she says. "Others would like to give them away.\"""")], [
 ("readPurpose","What is the article mainly about?","An unusual service in a store",["A shortage of cashiers in supermarkets","A machine that speeds up payment","A competition between two managers"],"Quầy tính tiền chậm để khách trò chuyện. Máy tự thanh toán là của chuỗi đối thủ."),
 ("readVocabInContext","In the article, the word \"yardstick\" in paragraph 3 is closest in meaning to","standard",["tool","distance","limit"],"By that yardstick: xét theo tiêu chuẩn đó, tức số món quét mỗi phút. Tool và distance là nghĩa đen của cây thước."),
 ("readScanning","What was one result of the change?","Employees stayed in their jobs.",["More items were scanned per minute.","Customers came to the store less often.","Several checkouts were closed."],"Not one cashier resigned. Số món quét mỗi phút thì giảm."),
 slot(2,"It would have been easier for them to buy everything at once.","Them là những khách ngày nào cũng đến mua một hai món. Câu sau giải thích vì sao họ vẫn đến: thiếu người trò chuyện."),
]),
("p7j", [("e-mail", "The water bill", """To: Rosalind Achterberg, Hotel Manager
From: Tomasz Zielinski, Maintenance
Date: August 14
Subject: The water bill

Dear Rosalind,

Our water bill for July was 40 percent higher than a year ago, although we had fewer guests. You asked me to look into it.

Like everyone else, I first suspected the swimming pool. I marked the water level with tape on a Monday evening, and by Thursday it had barely moved. The pool is not to blame. I then read the meter at midnight and again at five in the morning, when nobody should be using water. In those five hours, it had counted 900 liters.

It took me two evenings to find the cause. The sprinklers behind the tennis courts are controlled by a timer, which was replaced in June. The new one had been set to water the grass every two hours, day and night. Since nobody plays tennis at three in the morning, nobody saw it. I have corrected the timer, and last night the meter did not move at all.

That leaves the bill itself. The company that installed the timer should have checked the settings, and I have written to ask them to pay part of the extra cost, which comes to about $1,100. I am hopeful, because they have looked after our equipment for years and would like to go on doing so.

In future, I suggest that we read the meter on the first of every month rather than wait for the bill. It takes five minutes, and I am happy to do it.

On a brighter note, the grass has never looked better.

Tomasz""")], [
 ("readPurpose","Why did Mr. Zielinski write the e-mail?","To explain the cause of an expense",["To request a larger maintenance budget","To recommend closing a swimming pool","To report the theft of some equipment"],"Bà Achterberg nhờ tìm lý do tiền nước tăng, ông báo thủ phạm là bộ hẹn giờ tưới cỏ."),
 ("readScanning","How did Mr. Zielinski find out that the pool was not the problem?","By checking the height of the water",["By emptying the pool over a weekend","By reading a meter at midnight","By comparing two monthly bills"],"Dán băng đánh dấu mực nước, ba ngày sau gần như không đổi. Đọc đồng hồ nửa đêm là bước sau đó."),
 ("readInference","What is suggested about the company that installed the timer?","It wants to keep the hotel as a client.",["It has refused to share the cost.","It was hired for the first time in June.","It makes its own equipment."],"They have looked after our equipment for years and would like to go on doing so."),
 ("readScanning","What does Mr. Zielinski recommend?","Checking water use every month",["Planting a different kind of grass","Buying another timer","Limiting the use of the tennis courts"],"Read the meter on the first of every month."),
]),
]

MULTI = [
("p7k", [("flyer", "Merriton Coaches: Autumn Day Trips", """Saturday, September 20: Castle Dunmore, castle and gardens, $48
Sunday, September 28: Port Isley, harbor museum and fish market, $39
Saturday, October 4: Lake Arden, boat ride, $55
Sunday, October 12: Hollin Village, craft fair, $35

Prices include travel and entrance fees but not meals. All coaches leave from Merriton Town Hall at 8:00 A.M. and return by 7:00 P.M.

Groups of eight or more receive 15 percent off.

Tickets cannot be refunded in the two weeks before a trip, but they may be passed on to another person at any time. Simply send us the new name."""),
("e-mail", "Our group on October 4", """To: Merriton Coaches
From: Delphine Roux
Date: September 22
Subject: Our group on October 4

Hello,

I have booked nine seats for my walking club on your trip of October 4. Two things have changed.

First, one of our members, Mr. Gill, has broken his ankle. His sister, Harriet Gill, would like to go in his place.

Second, another member now uses a wheelchair. Would she be able to get onto the boat? If not, the whole group would prefer to go to the craft fair on the following weekend, as long as you still have room for us.

Several of us went to Castle Dunmore with you on Saturday, and I must say that our driver, Bruno, was wonderful. When two of us got lost in the gardens, he waited for twenty minutes and greeted us with a smile.

Delphine Roux""")], [
 ("readScanning","What is included in the price of every trip?","Admission fees",["A meal","A boat ride","A guided walk"],"Prices include travel and entrance fees but not meals. Đi thuyền chỉ có ở Lake Arden."),
 ("readCrossReference","What is most likely true about the price that Ms. Roux's club paid?","It was reduced.",["It was refunded in part.","It covered the cost of lunch.","It was the lowest of the four."],"Nhóm chín người, mà từ tám người trở lên được giảm 15 phần trăm."),
 ("readCrossReference","What will Merriton Coaches most likely say about Mr. Gill's ticket?","His sister may use it.",["It will be refunded in full.","It is valid for a different trip.","It cannot be transferred."],"Vé được chuyển cho người khác bất cứ lúc nào. Còn 12 ngày là đến chuyến đi nên không hoàn tiền nữa."),
 ("readCrossReference","If the boat is not suitable, where would the group like to go?","Hollin Village",["Castle Dunmore","Port Isley","Lake Arden"],"The craft fair on the following weekend: tra tờ quảng cáo là Hollin Village, 12/10.",3),
 ("readInference","What is suggested about Bruno?","He was patient with some passengers.",["He knows a great deal about gardens.","He took a wrong turn on the way.","He is a member of a walking club."],"Chờ hai mươi phút mà vẫn tươi cười. Người đi lạc là khách."),
]),
("p7l", [("policy", "Dalgaard Engineering: Travel Policy", """Trains: Standard class. First class is permitted on journeys of more than three hours.
Hotels: Up to $180 per night. A higher rate must be approved in writing by your manager before you travel.
Meals: Up to $60 per day. Receipts are not needed for meals under $15.
Taxis: Only where there is no public transportation, or after 10:00 P.M.

Send your claim, with receipts, to the accounts department within 30 days of your return. Late claims will not be paid."""),
("e-mail", "Your trip to Rotterdam", """To: Noor Aziz
From: Lars Ekdahl, Accounts
Date: June 16
Subject: Your trip to Rotterdam

Dear Noor,

I have been through your claim for May 19 to 21. Most of it is fine and will be paid on Friday. That includes your first-class train tickets.

Two items need attention. The hotel cost $210 per night. I know that the city was full that week because of the trade fair, and I do not doubt that you had no choice, but I have nothing in writing. If Ms. Petrov gave her approval beforehand, please forward me her message. Second, the receipt for your taxi on May 20 does not show a time. If you remember when you took it, just tell me.

Finally, you apologized for having no receipt for a $12 lunch. There is no need to.

Please reply by Wednesday. After that, the system will not let me reopen your claim.

Lars""")], [
 ("readCrossReference","What is suggested about Ms. Aziz's train journey?","It lasted more than three hours.",["It cost less than a flight.","It was booked on the day of travel.","It was delayed by a trade fair."],"Vé hạng nhất được thanh toán, mà quy định chỉ cho hạng nhất khi đi hơn ba tiếng."),
 ("readCrossReference","Why has the hotel cost not been approved yet?","It was above the usual limit.",["The receipt was lost.","The hotel was outside the city.","Ms. Petrov refused to accept it."],"210 đô một đêm, vượt mức 180 đô nên cần quản lý duyệt bằng văn bản trước chuyến đi."),
 ("readCrossReference","Why does Mr. Ekdahl ask about the time of a taxi ride?","Late rides are treated differently.",["The fare seems too high.","The driver wrote the wrong date.","Ms. Aziz missed her last train."],"Taxi chỉ được thanh toán khi không có phương tiện công cộng hoặc sau 10 giờ tối."),
 ("readCrossReference","Why does Ms. Aziz not need a receipt for her lunch?","The meal was inexpensive.",["She was eating with a client.","The restaurant did not issue one.","Ms. Petrov had already paid for it."],"Bữa trưa 12 đô, mà bữa dưới 15 đô thì không cần hoá đơn."),
 ("readScanning","What is Ms. Aziz asked to do by Wednesday?","Supply some information",["Submit a new claim form","Return some money","Meet with her manager"],"Please reply by Wednesday: gửi lại thư duyệt và cho biết giờ đi taxi."),
]),
("p7m", [("Web page", "Food Safety Certificate: Spring Exams", """March 8, Eastbrook (register by February 20)
March 22, Halden (register by March 5)
April 5, Eastbrook (register by March 19)
April 26, Norwick (register by April 9)

The fee is $75. Registrations are accepted for up to five days after the deadline for an additional $30.

The exam has a practical section and a written section. You need a total of 70 points to pass. Results are mailed three weeks after the exam.

Candidates who score between 60 and 69 points may repeat the written section only, at a cost of $40."""),
("e-mail", "April exam", """To: Certificate Exams Office
From: Cosmin Radu
Date: March 21
Subject: April exam

Hello,

I am opening a café in Eastbrook on May 1, and I have just learned that I need a food safety certificate by then. Is there still time to register for the exam in Eastbrook on April 5? I am aware of the additional charge.

I would rather not wait for the one in Norwick. Even if I passed, I would not have my results before the café opens.

Cosmin Radu"""),
("e-mail", "Your exam on April 5", """To: Cosmin Radu
From: Certificate Exams Office
Date: April 17
Subject: Your exam on April 5

Dear Mr. Radu,

I am writing ahead of your official letter because I know that time is short. Your total was 66 points. You did very well in the practical section but lost points in the written one, mainly on the storage of cold food.

You could take the next step at our Eastbrook office on April 24. In view of your opening date, we would mark your paper on the same day. Please let me know by April 21.

I have attached our study booklet. Pages 12 to 15 deal with the questions that you missed.

Good luck,
Hanne Vestergaard""")], [
 ("readScanning","What is stated about the exam results?","They are sent by mail.",["They are posted on a Web site.","They are ready within five days.","They cost an additional $30."],"Results are mailed three weeks after the exam."),
 ("readCrossReference","How much did Mr. Radu most likely pay to register in March?","$105",["$40","$75","$115"],"Hạn đăng ký 19/3, ông viết ngày 21/3 nên phải nộp thêm 30 đô: 75 + 30 = 105.",2),
 ("readCrossReference","What is the problem with the exam in Norwick?","The results would come too late.",["The journey would be too long.","The deadline has already passed.","It does not have a practical section."],"Thi 26/4, ba tuần sau mới có kết quả, mà quán mở ngày 1/5. Hạn đăng ký 9/4 thì vẫn còn."),
 ("readCrossReference","What does Ms. Vestergaard suggest that Mr. Radu do on April 24?","Repeat part of the exam",["Open his café","Collect his certificate","Take another practical test"],"Được 66 điểm, nằm trong khoảng 60–69 nên chỉ phải thi lại phần viết."),
 ("readScanning","What has Ms. Vestergaard sent to Mr. Radu?","Some study material",["A corrected exam paper","A map of Eastbrook","A new registration form"],"I have attached our study booklet."),
]),
("p7n", [("list", "Harbor Light: Works on Loan", """Exhibition: October 4 to January 25

Evening Boats, oil painting. Lent by the Strand Gallery until January 31.
The Net Menders, watercolor. Lent by Karl Osterman until December 15.
Low Tide, photograph. Lent by the artist, Rhea Kapoor, until January 31.
Selwick in 1900, wooden model. Lent by the town of Selwick until March 1.

Please note: Watercolors must be shown in low light."""),
("e-mail", "Gap on the north wall", """To: Exhibition Team
From: Judith Amsel
Date: November 28
Subject: Gap on the north wall

Dear all,

I had hoped that Mr. Osterman would let us keep his painting until the exhibition closes. He called this morning to say that he cannot, because he is giving it to his son as a wedding present. It will have to go back on the date that we agreed.

That leaves a gap on the north wall for the last six weeks. Ms. Kapoor has offered us another photograph, Slipway, which shows a boat being pulled out of the water. It is exactly the same width as the painting. What is more, we could finally turn up the lamps in that corner.

If nobody objects, I will collect it on December 12.

Judith"""),
("comment card", "Tell Us What You Think", """Date of visit: December 28
Name: Fergus Boyle

We came in to get out of the rain and stayed for three hours. My favorite was the big photograph on the north wall of a boat coming out of the water. My father, who grew up in Selwick, spent half an hour in front of the model and found the house where he was born.

Two suggestions. The labels could be larger. And why does the café close at four when the museum is open until six?""")], [
 ("readScanning","Which work had to be returned first?","The Net Menders",["Evening Boats","Low Tide","Selwick in 1900"],"Mượn đến 15/12, sớm nhất trong bốn món.",1),
 ("readScanning","Why does Mr. Osterman want his painting back?","He plans to give it away.",["He wishes to sell it.","It needs to be repaired.","Another museum wants to show it."],"He is giving it to his son as a wedding present."),
 ("readCrossReference","Why would brighter lamps be possible on the north wall?","A watercolor would no longer be there.",["The wall would be painted white.","The exhibition would be nearly over.","The new work would be much larger."],"Danh sách ghi tranh màu nước phải để ánh sáng yếu. Thay bằng ảnh chụp thì bật đèn sáng được."),
 ("readCrossReference","Whose work did Mr. Boyle like best?","Ms. Kapoor's",["Mr. Osterman's","Ms. Amsel's","The Strand Gallery's"],"Ảnh con thuyền được kéo lên bờ trên tường bắc là Slipway của bà Kapoor."),
 ("readScanning","What does Mr. Boyle suggest?","Extending the hours of a café",["Adding more photographs","Moving a wooden model","Lowering an entrance fee"],"Why does the café close at four when the museum is open until six?"),
]),
("p7o", [("price list", "HandyNest: Furniture Assembly", """Chair or small table: $20
Desk: $45
Bed: $60
Wardrobe: $85
Fixing an item to the wall: $15 per item

Visits that begin after 6:00 P.M. cost an additional $25.
For bookings of $200 or more, we take away all packaging at no charge.
If a job cannot be finished because a part is missing, we will come back and complete it for free, at any time of day."""),
("booking confirmation", "HandyNest: Booking 3381", """Customer: Marisol Vega
Date: Wednesday, August 13
Time: 6:30 P.M.
Worker: Emil Nordin

Two wardrobes: $170
One desk: $45
Evening visit: $25
Total: $240"""),
("e-mail", "Booking 3381", """To: HandyNest
From: Marisol Vega
Date: August 14
Subject: Booking 3381

Hello,

Emil arrived on time last night and put the two wardrobes together so fast that I barely had time to make tea. Unfortunately, the box with the desk contained two left legs and no right one. The store will send me the correct leg on Monday. When could Emil come back? Any evening next week would suit me.

He also noticed that the wardrobes lean forward slightly, because my old floor is not level. He recommended fixing both of them to the wall. Could he do that on the same visit? I have a small child, so I would like to be safe.

One thing puzzles me. My hallway is still full of cardboard. I had expected it to be gone.

Marisol Vega""")], [
 ("readScanning","What is indicated about Booking 3381?","It cost more because of the time of day.",["It was changed at the customer's request.","It included four pieces of furniture.","It was made by Mr. Nordin."],"Evening visit: $25. Đồ đạc chỉ có ba món."),
 ("readScanning","What was the problem with the desk?","It came with an incorrect part.",["It was too heavy to move.","It was scratched by a worker.","It was the wrong color."],"Two left legs and no right one: hai chân trái, thiếu chân phải."),
 ("readCrossReference","How much will Ms. Vega most likely pay to have the desk completed?","Nothing",["$25","$45","$60"],"Thiếu linh kiện thì quay lại làm miễn phí, at any time of day nên cũng không tính phụ phí buổi tối.",0),
 ("readCrossReference","How much will it cost to have the wardrobes fixed to the wall?","$30",["$15","$20","$85"],"15 đô mỗi món, hai tủ là 30 đô.",2),
 ("readCrossReference","What did Mr. Nordin forget to do?","Remove some packaging",["Level a floor","Bring a tool","Collect a payment"],"Đơn 240 đô, từ 200 đô trở lên được dọn bao bì miễn phí, mà hành lang vẫn đầy bìa cứng."),
]),
]
