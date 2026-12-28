"""Test 2, Reading: the words only. make_reading_packs.py builds the packs."""

SLOTS = ["[1]", "[2]", "[3]", "[4]"]
def slot(n, sentence, why):
    prompt = ("In which of the positions marked [1], [2], [3], and [4] does the "
              f"following sentence best belong?\n\"{sentence}\"")
    return ("readSentencePlacement", prompt, SLOTS[n-1], [s for i, s in enumerate(SLOTS) if i != n-1], why, n-1)

PART5 = [
 ("vocabCollocation","The museum has ------- visitors to reserve their tickets online during the holiday season.","urged",["suggested","insisted","demanded"],"Chỉ urge đi được với someone to do something. Suggest và demand cần that hoặc danh từ, insist cần on hoặc that."),
 ("grammarConjunction","------- the renovation is finished, the accounting team will share the second floor with marketing.","Until",["During","Despite","Whether"],"Phía sau là mệnh đề nên loại During và Despite. Whether cần vế or not. Chung tầng cho đến khi sửa xong: Until."),
 ("grammarWordForm","Sales of the new tablet fell ------- short of the target that was set in January.","considerably",["considerable","considerate","consideration"],"Bổ nghĩa cho cụm fell short nên cần trạng từ. Considerate là chu đáo, chỉ giống về mặt chữ."),
 ("grammarTense","Had the shipment been insured, the company ------- the full value of the damaged goods.","would have recovered",["will recover","had recovered","recovered"],"Had ... been là đảo ngữ của câu điều kiện loại ba, nên vế chính dùng would have + quá khứ phân từ."),
 ("grammarPreposition","The study was carried out ------- collaboration with two universities in Lisbon.","in",["by","on","under"],"Cụm cố định: in collaboration with."),
 ("vocabCollocation","Because the two systems are not -------, files must be converted before they are shared.","compatible",["comparable","compact","competent"],"Compatible: dùng được với nhau. Comparable là so sánh được, bẫy vì chỉ khác vài chữ cái."),
 ("grammarPronoun","Ms. Ibarra prefers to review every contract ------- rather than leave the task to her assistants.","herself",["her","hers","she"],"Câu đã đủ chủ ngữ và tân ngữ, nên chỗ trống chỉ có thể là đại từ phản thân để nhấn mạnh: tự bà làm."),
 ("grammarConjunction","Employees may work from home on Fridays ------- their managers have approved the arrangement in advance.","as long as",["as if","so that","as well as"],"Điều kiện: miễn là quản lý đã duyệt trước. So that chỉ mục đích, as well as nối hai thành phần ngang hàng."),
 ("vocabCollocation","The hotel's room rates ------- considerably depending on the season.","vary",["alternate","adapt","revise"],"Giá thay đổi tuỳ mùa: vary. Alternate là luân phiên giữa hai thứ, revise thì cần tân ngữ."),
 ("grammarPreposition","The new stadium is ------- walking distance of three subway stations.","within",["among","along","beside"],"Cụm cố định: within walking distance of."),
 ("grammarPreposition","All visitors must sign in at the reception desk, ------- of whether they have an appointment.","regardless",["regarding","instead","aside"],"Regardless of whether: bất kể có hẹn hay không. Regarding không đi với of, instead of nghĩa là thay vì."),
 ("grammarWordForm","The plant manager insists on ------- informed of any change to the delivery schedule.","being",["be","been","is"],"Sau giới từ on phải là danh động từ. Dạng bị động nên là being informed."),
 ("grammarConjunction","------- impressed were the judges that they awarded an additional prize.","So",["Such","Very","Too"],"Đảo ngữ So + tính từ + be + chủ ngữ + that. Such đi với danh từ, too đi với to."),
 ("vocabCollocation","The director kept her remarks ------- so that there would be time for questions.","brief",["scarce","slight","narrow"],"Lời phát biểu ngắn gọn: brief remarks. Scarce là khan hiếm, slight là nhẹ, không đáng kể."),
 ("grammarPreposition","------- the exception of the gift shop, the entire building will close at five o'clock today.","With",["At","By","For"],"Cụm cố định: with the exception of."),
 ("vocabCollocation","Tenants are ------- for any damage that is caused by their guests.","liable",["reliable","capable","eligible"],"Liable for damage: chịu trách nhiệm bồi thường. Eligible for là đủ điều kiện để nhận một quyền lợi."),
 ("grammarTense","It has been three years since the firm last ------- its logo.","changed",["has changed","changes","had changed"],"It has been ... since + quá khứ đơn. Bẫy là has changed vì trong câu đã có has been."),
 ("grammarPronoun","The firm interviewed eight candidates, two of ------- were later offered positions.","whom",["them","which","who"],"Cần đại từ quan hệ chỉ người sau giới từ of. Them sẽ tạo thành hai câu nối nhau bằng dấu phẩy, sai ngữ pháp."),
 ("grammarConjunction","The printer has sold poorly, ------- because of its price than because of its size.","less",["as","so","such"],"Nhìn chữ than: cần dạng so sánh hơn. Less because of A than because of B: vì B nhiều hơn vì A."),
 ("vocabCollocation","Rising fuel costs have forced the airline to ------- its plans for a second daily flight to Oslo.","abandon",["evacuate","vacate","desert"],"Abandon a plan: từ bỏ kế hoạch. Evacuate, vacate và desert đều là rời bỏ một nơi chốn."),
 ("grammarWordForm","Residents have expressed ------- over the proposed changes to the bus network.","concern",["concerned","concerning","concernedly"],"Expressed cần tân ngữ là danh từ: express concern over something."),
 ("grammarPreposition","The assembly instructions were written ------- beginners in mind.","with",["for","to","by"],"Cụm cố định: with someone in mind. For beginners tự nó đúng, nhưng còn in mind ở phía sau."),
 ("vocabCollocation","The two departments worked closely together to ------- that the product launch went smoothly.","ensure",["assure","reassure","secure"],"Ensure that: bảo đảm việc gì xảy ra. Assure và reassure cần một người làm tân ngữ trước that."),
 ("grammarConjunction","The contract may not be renewed, in ------- case all equipment must be returned within ten days.","which",["that","such","whose"],"Sau dấu phẩy cần từ nối hai mệnh đề: in which case. In that case chỉ dùng được khi bắt đầu câu mới."),
 ("grammarWordForm","------- with the terms of the agreement, the supplier signed it the same day.","Satisfied",["Satisfying","Satisfaction","Satisfies"],"Nhà cung cấp là bên được làm hài lòng nên dùng quá khứ phân từ: (Being) satisfied with."),
 ("vocabCollocation","Attendance at the workshop is -------, but those who come will receive a certificate.","optional",["alternative","indifferent","spontaneous"],"But cho thấy không bắt buộc: optional. Alternative là phương án thay thế."),
 ("grammarPreposition","Profits rose by 12 percent last year, largely ------- to strong demand in South America.","owing",["because","according","despite"],"Owing to: nhờ, do. Because đi với of, còn according to nghĩa là theo như."),
 ("vocabCollocation","The committee will ------- its final decision until all of the bids have been examined.","defer",["refer","confer","infer"],"Defer until: hoãn đến khi. Ba từ kia cùng đuôi: tham khảo, hội ý, suy ra."),
 ("grammarWordForm","Of the three routes to the coast, the one through the valley is by far the most -------.","scenic",["scenery","scene","scenically"],"Sau is the most cần tính từ. Scenery là danh từ, bẫy vì cùng nghĩa phong cảnh."),
 ("grammarConjunction","The more carefully the data are checked, ------- errors the final report will contain.","the fewer",["the less","fewer","the fewest"],"Cấu trúc The more ..., the fewer ...: vế sau cũng cần the. Errors đếm được nên không dùng less."),
]

PART6 = [
("p6a", [("e-mail", "Laptop replacement", """To: All Staff
From: Information Technology
Subject: Laptop replacement

Laptops that were issued before 2023 ___(131)___ during the week of May 11. If yours is on the attached list, please copy any personal files to the shared drive beforehand. ___(132)___.

A technician will come to your desk to set up the new machine. The process takes about forty minutes. ___(133)___, you will be able to use one of the spare computers on the fourth floor.

If you will be away that week, write to us by May 4 so that we can arrange a different time. Machines that have not been exchanged by May 22 will no longer ___(134)___ to the company network.""")], [
 ("grammarTense","","will be replaced",["have been replaced","are replacing","had replaced"],"Tuần 11/5 còn ở phía trước vì nhân viên phải chuẩn bị trước, và máy thì được thay: tương lai bị động."),
 ("textInsertSentence","","Anything left on the old machine will be erased",["The shared drive will be closed for repairs that week","The attached list has now been removed","New laptops were delivered to every employee last month"],"Câu trước dặn chép dữ liệu ra ổ chung. Câu chèn nêu lý do phải làm vậy."),
 ("textCohesion","","In the meantime",["On the contrary","As a consequence","For instance"],"Trong bốn mươi phút chờ cài máy thì dùng máy dự phòng: in the meantime."),
 ("vocabCollocation","","connect",["attach","apply","gather"],"Connect to a network: kết nối vào mạng. Attach là đính kèm hoặc gắn vật này vào vật kia."),
]),
("p6b", [("article", "Pedal Power in Marlow", """MARLOW (June 8)—The city's bicycle-sharing program has attracted far more riders than planners had predicted. ___(135)___ opening in April, it has recorded over 90,000 trips, nearly double the original estimate.

The popularity of the program has created a problem, however. By nine in the morning, the stations downtown are full, while those in the suburbs are empty. ___(136)___. Eight employees now work through the night, moving bicycles from one end of the city to the other.

Program director Hana Kovar says that a more ___(137)___ solution is needed. Beginning next month, riders who return a bicycle to a suburban station before 10:00 A.M. will receive a free trip. "If this works," Ms. Kovar said, "we ___(138)___ far fewer trucks on the road at night.\"""")], [
 ("grammarPreposition","","Since",["Until","Upon","Within"],"It has recorded là hiện tại hoàn thành, đi với mốc bắt đầu: since opening in April. Upon opening chỉ đúng một thời điểm."),
 ("textInsertSentence","","As a result, trucks have to redistribute them",["The suburbs are also served by two bus lines","Fees for the program will rise in the autumn","Many residents prefer to drive to work"],"Them là xe đạp dồn về một phía. Câu sau tả tám nhân viên chở xe suốt đêm, còn trucks được nhắc lại ở cuối bài."),
 ("vocabCollocation","","lasting",["late","final","previous"],"Lasting solution: giải pháp lâu dài, trái với việc đêm nào cũng phải chở xe. Final solution không hợp vì đây mới là thử nghiệm."),
 ("grammarTense","","will need",["needed","would have needed","have needed"],"Câu điều kiện loại một: If this works, we will need."),
]),
("p6c", [("notice", "Lost Property at Kingsway Station", """Items found at Kingsway Station or on our trains are kept at the Lost Property Office, ___(139)___ is located beside Platform 1. The office is open from 8:00 A.M. to 6:00 P.M. every day except Sunday.

To claim an item, you must describe it in detail and show some form of identification. If you are unable to come in person, a friend may collect the item ___(140)___ your behalf, provided that he or she has a signed letter from you.

We keep most items for sixty days. ___(141)___. Food and other perishable goods, however, are thrown away at the end of each day.

A small fee is charged for each item that is returned. The money is used ___(142)___ the cost of running the office.""")], [
 ("grammarPronoun","","which",["that","where","it"],"Sau dấu phẩy không dùng that. Where không làm chủ ngữ của is located được, còn it sẽ tạo hai câu nối bằng dấu phẩy."),
 ("grammarPreposition","","on",["in","for","by"],"Cụm cố định: on someone's behalf, tức là thay mặt."),
 ("textInsertSentence","","After that, they are donated to local charities",["The station was last renovated ten years ago","Tickets can be purchased from the machines on Platform 1","Please keep your belongings with you at all times"],"After that nối với sixty days, they là items. Câu sau có however, đưa ra trường hợp ngoại lệ là đồ ăn."),
 ("grammarWordForm","","to cover",["covering","covered","covers"],"Be used to do something: được dùng để làm gì. Nếu là be used to doing thì nghĩa thành quen với việc gì."),
]),
("p6d", [("letter", None, """Dear Professor Achebe,

On behalf of the organizing committee, I am writing to confirm your participation in the Coastal Cities Conference, which will be held in Trieste from October 6 to 8. We are delighted that you have agreed to ___(143)___ the opening address.

Your talk is scheduled for 9:30 A.M. on October 6. We ask that all speakers ___(144)___ at least one hour before they are due to begin so that our technicians can test the sound. ___(145)___.

The committee will pay for your flight and for three nights at the Hotel Adria. Please keep the receipts for any meals ___(146)___ you purchase during your stay, as these costs will be reimbursed as well.

We look forward to welcoming you to Trieste.

Sincerely,
Giulia Moretti""")], [
 ("vocabCollocation","","deliver",["tell","express","pronounce"],"Deliver an address: đọc bài phát biểu. Address ở đây không phải là địa chỉ."),
 ("grammarTense","","arrive",["will arrive","arrived","arriving"],"Ask that + chủ ngữ + động từ nguyên mẫu (thể giả định), không chia theo thì."),
 ("textInsertSentence","","If you plan to show slides, please send them to us by October 1",["Unfortunately, the conference has been moved to another city","Thank you for the slides that you showed us in your talk","The Hotel Adria is no longer accepting reservations"],"Nối tiếp phần chuẩn bị kỹ thuật cho bài nói. Bài nói chưa diễn ra, và khách sạn thì đã được đặt."),
 ("grammarPronoun","","that",["what","when","whose"],"Cần đại từ quan hệ thay cho meals, làm tân ngữ của purchase. What không đứng sau danh từ."),
]),
]

SINGLE = [
("p7a", [("text message chain", None, """Nora Fields (3:40 P.M.)
I'm at the printer's. The programs for tonight's concert are ready, but they've used last year's photo on the cover.

Ben Aguilar (3:42 P.M.)
Oh, no. How many did they print?

Nora Fields (3:43 P.M.)
All 400. They'll redo them free of charge, but not before nine tonight.

Ben Aguilar (3:45 P.M.)
The doors open at seven. Is everything inside correct?

Nora Fields (3:46 P.M.)
I've checked it twice. The musicians, the order of the pieces, the sponsors. It's all fine.

Ben Aguilar (3:48 P.M.)
Then nobody will mind. Bring them over.

Nora Fields (3:49 P.M.)
All right. I'll see whether they'll take something off the bill, though.""")], [
 ("readScanning","What problem does Ms. Fields mention?","An image is out of date.",["Some names have been left out.","A print shop is about to close.","Too few copies were made."],"Last year's photo on the cover: ảnh năm ngoái. Tên nhạc công và số lượng đều đúng."),
 ("readInference","At 3:48 P.M., what does Mr. Aguilar most likely mean when he writes, \"Then nobody will mind\"?","The programs are good enough to use.",["The concert can start later than planned.","The audience does not need a program.","The sponsors will pay for new copies."],"Nội dung bên trong đúng hết, và in lại thì không kịp giờ mở cửa. Ngay sau đó anh bảo mang tới."),
]),
("p7b", [("advertisement", "The Tool Shed: Borrow, Don't Buy", """Why buy a drill that you will use twice a year? For $60 annually, members of the Tool Shed can borrow up to four tools at a time and keep them for a week. Choose from more than 900 items, from ladders to sewing machines.

Is this your first time using a saw or another power tool? We ask every member to take our twenty-minute safety class before borrowing one. Classes are free and are held each Saturday at 10:00 A.M.

Do you have a tool that is gathering dust? Give it to us in working condition, and we will add three months to your membership.

Late returns cost $2 per day for each item.""")], [
 ("readScanning","What must members do before they borrow a power tool?","Attend a short class",["Pay an additional deposit","Show a professional license","Reserve it a week in advance"],"We ask every member to take our twenty-minute safety class."),
 ("readScanning","How can members extend their membership at no cost?","By donating an item",["By working on Saturdays","By recommending it to a friend","By returning tools ahead of time"],"Give it to us ... we will add three months to your membership. Give được diễn đạt lại thành donate."),
]),
("p7c", [("notice", "New at Harmon Public Library: Pickup Lockers", """Starting on April 2, you can collect the items you have reserved from the lockers beside our main entrance at any hour of the day or night.

When your items arrive, we will send a six-digit code to your phone. Enter it on the screen, and your locker will open. Items are held for five days. After that, they go to the next person on the waiting list.

Each locker holds up to three books of ordinary size. Large art books, musical instruments, and board games must still be picked up from the front desk during opening hours. To use the lockers, choose "Locker" when you make a reservation online.""")], [
 ("readInference","What is suggested about the lockers?","They can be used when the library is closed.",["They will take the place of the front desk.","They are available for a small monthly fee.","They are large enough for any library item."],"At any hour of the day or night. Quầy vẫn hoạt động, và sách khổ lớn không để tủ được."),
 ("readScanning","What will happen to a reserved book that is not collected within five days?","It will be offered to someone else.",["It will be moved to the front desk.","It will be put in a larger locker.","It will be mailed to the borrower."],"They go to the next person on the waiting list."),
]),
("p7d", [("e-mail", "Your lighthouse photograph", """To: Rui Duarte
From: Clara Hoffmann, Wayfarer Magazine
Date: March 9

Dear Mr. Duarte,

I am the picture editor of Wayfarer, a travel magazine with around 80,000 readers. While preparing an article about the Portuguese coast for our June issue, I came across your photograph of the lighthouse at Cabo Velho. It captures exactly the mood that the writer describes, and we would very much like to print it.

We pay $200 for each image, and your name would appear beside it. If you are happy for us to go ahead, please send me a larger file by March 20, since the version on your Web site would not be clear enough in print. We would use the picture only once and would not pass it on to anyone else.

I look forward to hearing from you.

Clara Hoffmann""")], [
 ("readPurpose","Why did Ms. Hoffmann write to Mr. Duarte?","To ask permission to publish his work",["To invite him to write an article","To hire him to photograph a lighthouse","To let him know that he won a contest"],"We would very much like to print it, và If you are happy for us to go ahead: xin phép đăng ảnh có sẵn."),
 ("readScanning","What is Mr. Duarte asked to provide?","A better copy of a picture",["A description of the coast","A list of his usual prices","A link to his Web site"],"Send me a larger file, vì bản trên trang web in ra không đủ nét."),
]),
("p7e", [("Web page", "The Old Mill: Hire Our Hall", """The Old Mill has been the setting for weddings, concerts, and company parties since 1998. The main hall seats 140 guests for dinner or 200 for a performance.

What it costs. The hall is $900 per day from Monday to Thursday and $1,600 from Friday to Sunday. Tables, chairs, and the use of our kitchen are included. Tablecloths and dishes can be rented separately.

Food and drink. You are welcome to work with any caterer you like, or to cook for yourselves. We ask only that the kitchen be left as you found it.

Music. Because we have neighbors, music must end by 11:00 P.M. The riverside terrace may be used until 9:00 P.M.

Changing your plans. A deposit of 25 percent is required to hold a date. If you cancel more than 60 days before the event, we will return it in full. After that, we will keep the deposit unless another party takes the date.""")], [
 ("readScanning","What is included in the price of the hall?","Access to a kitchen",["Dishes and tablecloths","A choice of caterers","Live music on the terrace"],"Tables, chairs, and the use of our kitchen are included. Khăn trải bàn và bát đĩa phải thuê riêng."),
 ("readInference","What is implied about the Old Mill?","It is located close to some homes.",["It is open only on weekends.","It was built in 1998.","It has its own catering staff."],"Because we have neighbors, music must end by 11:00. Năm 1998 là lúc bắt đầu tổ chức tiệc, không phải năm xây."),
 ("readScanning","When might a customer who cancels late have a deposit returned?","When someone else books the same date",["When the event is held on a weekday","When the weather is unsuitable","When a new date is chosen within 60 days"],"We will keep the deposit unless another party takes the date."),
]),
("p7f", [("article", "Wrapped in Seaweed", """PORT LARNE (September 14)—When Aoife Brennan was laid off from a plastics company in 2019, she took her severance pay to the beach. "I walked there every day for a month," she says, "and I kept tripping over the answer."

The answer was seaweed. Brennan's firm, Tidewrap, now turns it into a clear film that keeps sandwiches fresh for three days and dissolves in hot water. Two supermarket chains already use it, and a third is expected to follow in the spring.

It has not been an easy ride. The first version tasted faintly of the sea, which customers did not appreciate, and it took Brennan and her partner, chemist Dev Malhotra, eighteen months to get rid of the flavor. The film also costs about twice as much as ordinary plastic. Malhotra expects that gap to close once the company moves into its new factory, which will have five times the capacity of the present one.

The factory is due to open in January on the site of a former fish market. Brennan intends to hire forty people, and she has already written to a dozen of her old colleagues. "They know more about film than anyone," she says.""")], [
 ("readScanning","What is true about Ms. Brennan?","She used to work with plastics.",["She is a trained chemist.","She once ran a supermarket.","She grew up in a fishing family."],"Laid off from a plastics company. Nhà hoá học là Dev Malhotra, còn chợ cá chỉ là địa điểm nhà máy mới."),
 ("readVocabInContext","In the article, the word \"ride\" in paragraph 3 is closest in meaning to","experience",["vehicle","distance","promise"],"Not been an easy ride: chặng đường không dễ dàng. Vehicle và distance là nghĩa đen."),
 ("readInference","What is suggested about the price of Tidewrap's film?","It may fall when production increases.",["It has doubled since the first version.","It is lower than that of ordinary plastic.","It is set by the supermarkets that use it."],"Đang đắt gấp đôi nhựa thường, nhưng khoảng cách sẽ thu hẹp khi có nhà máy công suất gấp năm lần."),
]),
("p7g", [("letter", None, """Dear Ms. Castellanos,

We are delighted to tell you that the first printing of Suppers by the Lake has sold out in just seven weeks. — [1] —. A second printing of 10,000 copies has been ordered and should be in stores by November 3, in good time for the holidays.

Before the new copies are printed, we have an opportunity to correct any errors. — [2] —. Several readers have pointed out that the recipe for plum cake on page 88 does not say how much butter is needed. If you have noticed anything else, please let me know by October 10. — [3] —. Unfortunately, we cannot add new recipes or replace photographs at this stage.

Finally, the Lakeside Food Festival has asked whether you would give a cooking demonstration there on November 15. — [4] —. The organizers can offer a fee of $500 as well as travel expenses. If the idea appeals to you, I would be happy to put you in touch with them.

With warm congratulations,
Theo Lindgren
Harrow Lane Books""")], [
 ("readInference","Who most likely is Ms. Castellanos?","The author of a cookbook",["The organizer of a festival","The owner of a bookstore","The editor of a food magazine"],"Suppers by the Lake có công thức nấu ăn, bán hết trong bảy tuần, và bà được hỏi về lỗi trong sách."),
 ("readScanning","What is the problem with page 88?","A quantity is missing.",["A photograph is unclear.","A recipe is printed twice.","A title is misspelled."],"Does not say how much butter is needed: thiếu lượng bơ."),
 slot(4,"The event attracts around 5,000 visitors each year.","The event là lễ hội ẩm thực, chỉ được nhắc đến ngay trước vị trí [4]. Các đoạn trên chỉ nói về việc in lại sách."),
]),
("p7h", [("online chat discussion", None, """Ivy Chen (9:05 A.M.)
Good morning. The glass sculpture for the lobby of the Aldine Tower was due to leave Venice today, but the shipping company has just told me that its crate is two centimeters too tall for the plane.

Marcus Bell (9:07 A.M.)
Two centimeters! Can they build another one?

Ivy Chen (9:08 A.M.)
They can, but it would take four days, and it would miss Friday's flight as well.

Farid Nassar (9:10 A.M.)
The opening ceremony is on the 21st. When's the next flight after that?

Ivy Chen (9:11 A.M.)
The 19th. It would clear customs on the 20th at the earliest.

Marcus Bell (9:13 A.M.)
That's cutting it close. My team needs a full day to install it.

Farid Nassar (9:15 A.M.)
What about removing the base? It's a separate piece, isn't it? It could travel in a box of its own.

Ivy Chen (9:18 A.M.)
I've just asked the artist. She says that's fine, as long as someone from her studio repacks it.

Marcus Bell (9:19 A.M.)
Then it could still make Friday's flight.

Ivy Chen (9:21 A.M.)
Yes. She can send an assistant this afternoon. Farid, could you change the insurance? We'll have two items now rather than one.

Farid Nassar (9:22 A.M.)
I'm on it.""")], [
 ("readScanning","What is the problem with the crate?","It is slightly too large.",["It was damaged in Venice.","It was sent to the wrong airport.","It is made of an unsuitable material."],"Two centimeters too tall for the plane."),
 ("readInference","At 9:13 A.M., what does Mr. Bell most likely mean when he writes, \"That's cutting it close\"?","There would be very little time to spare.",["The sculpture might be cut by accident.","The lobby is too narrow for the sculpture.","The cost would be nearly over the budget."],"Hàng qua hải quan ngày 20, lắp mất một ngày, mà khai trương ngày 21. Cutting it close: sát giờ quá."),
 ("readScanning","What does Mr. Nassar suggest?","Shipping an item in two parts",["Postponing a ceremony","Using a different airline","Hiring a local artist"],"Removing the base ... travel in a box of its own: tháo đế ra gửi riêng."),
 ("readScanning","What will Mr. Nassar most likely do next?","Update an insurance policy",["Travel to Venice","Repack a sculpture","Contact a customs office"],"I'm on it trả lời lời nhờ change the insurance. Đóng gói lại là việc của trợ lý nghệ sĩ."),
]),
("p7i", [("article", "A Week in Someone Else's Shoes", """Every October, something odd happens at Verity Mutual, an insurance company with 600 employees. Accountants answer telephones. Lawyers sort the mail. — [1] —. For five days, a third of the staff trade jobs with a colleague from another department.

The exchange was the idea of Lucille Tran, who joined the company as head of personnel in 2018. At that time, she recalls, departments communicated almost entirely by written request, and each blamed the others for delays. "People weren't unkind," she says. "They just had no picture of what happened to a form after it left their desk." — [2] —.

The first exchange, with only twelve volunteers, was a modest affair. It paid off almost at once. A claims officer who spent the week in the mail room discovered that urgent letters were waiting until the afternoon because they arrived in the same color of envelope as everything else. Red envelopes were introduced the following Monday. — [3] —. The company estimates that this change alone saves its customers an average of two days.

Not every job can be traded. Employees who handle large payments are excluded for legal reasons, and nobody is ever sent to a post without a guide. — [4] —. Tran also admits that the week itself is slow, with about 20 percent less work completed than usual. She considers it a bargain. In last year's staff survey, 87 percent said that they knew whom to call when something went wrong. In 2018, the figure was 34 percent.""")], [
 ("readPurpose","What is the article mainly about?","A program that improves cooperation at a company",["A company that has trouble keeping its employees","A new method of training insurance salespeople","A survey of the most popular jobs in an industry"],"Đổi việc một tuần để các phòng ban hiểu nhau. Khảo sát chỉ là số liệu minh hoạ ở cuối."),
 ("readVocabInContext","In the article, the word \"modest\" in paragraph 3 is closest in meaning to","small",["shy","proper","cheap"],"Only twelve volunteers: quy mô nhỏ. Shy là nghĩa khiêm tốn, chỉ dùng cho người."),
 ("readScanning","What does Ms. Tran acknowledge about the exchange?","It temporarily reduces the amount of work done.",["It has been criticized by the legal department.","It is unpopular with employees who handle payments.","It costs more to organize each year."],"The week itself is slow, with about 20 percent less work. Người phụ trách thanh toán chỉ bị loại vì lý do pháp lý."),
 slot(3,"They are now opened before anything else.","They là những phong bì đỏ, vừa được nhắc ngay trước vị trí [3]. Câu sau gọi việc này là this change và nêu hiệu quả."),
]),
("p7j", [("e-mail", "Shuttle survey", """To: Department Heads
From: Oluwaseun Bako, Employee Services
Date: February 11
Subject: Shuttle survey

Dear colleagues,

Thank you for encouraging your teams to answer our survey about a shuttle bus between Ashford Station and our campus. Of our 520 employees, 388 replied, which is far more than I had dared to hope.

At first glance, the results are very favorable. Seventy-one percent said that they would use a shuttle. However, when we asked how often, most of them chose "only in bad weather." Just 64 people said that they would ride it every day. A bus with 30 seats, making three trips each morning and evening, would therefore be mostly empty from April to October.

I also learned something that I had not expected. More than a hundred people wrote, in the space for comments, that they would gladly cycle from the station if there were somewhere safe to leave a bicycle and somewhere to shower. We have neither at the moment. Adding both would cost about as much as running the bus for five months.

I am not suggesting that we give up on the shuttle altogether. A smaller vehicle, operating only from November to March, might well make sense, and I have asked two companies for quotes. But I would like us to look at the bicycle idea first, and I have invited Dana Whitcombe from Facilities to talk us through what would be involved. Please join us on February 18 at 2:00 P.M. in Room 210. If you cannot come, send someone who can speak for your department.

Oluwaseun Bako""")], [
 ("readInference","What is suggested about the number of replies to the survey?","It was higher than Mr. Bako had anticipated.",["It included replies from people outside the company.","It was too low to be useful.","It was limited to one reply per department."],"Far more than I had dared to hope: nhiều hơn mong đợi."),
 ("readInference","Why does Mr. Bako doubt that a daily shuttle would be worthwhile?","Few employees would use it regularly.",["No company is willing to operate it.","The station is too far from the campus.","Most employees already cycle to work."],"71 phần trăm nói sẽ đi, nhưng đa số chỉ khi thời tiết xấu, còn mỗi ngày chỉ có 64 người."),
 ("readScanning","What did many employees mention in their comments?","A lack of facilities for cyclists",["The high price of train tickets","The need for a larger parking area","A preference for flexible hours"],"Cần chỗ để xe đạp an toàn và chỗ tắm. We have neither at the moment."),
 ("readScanning","What will happen on February 18?","A proposal will be discussed.",["A shuttle service will begin.","Survey results will be released.","Two companies will present quotes."],"Ngày 18/2 họp để nghe Dana Whitcombe trình bày phương án xe đạp. Hai công ty chỉ được xin báo giá."),
]),
]

MULTI = [
("p7k", [("job advertisement", "Events Coordinator, Tarn Valley Botanical Garden", """The Tarn Valley Botanical Garden is looking for an events coordinator to manage its program of weddings, workshops, and evening concerts.

Requirements:
At least three years of experience in planning events
A valid driver's license
Willingness to work most weekends from May to September

Knowledge of a second language is an advantage. A background in gardening is welcome but not necessary, as training will be given.

The salary is $52,000 per year. Weekend work is balanced by days off during the week.

To apply, send a résumé and the names of two former supervisors to jobs@tarnvalley.example by March 15. Interviews will be held in the last week of March, and the position begins on May 1."""),
("e-mail", "Events coordinator position", """To: jobs@tarnvalley.example
From: Mireille Fontaine
Date: March 12

Dear Hiring Manager,

I would like to apply for the position of events coordinator. For the past five years, I have organized conferences at the Hotel Belgrave, where I am responsible for a team of four. I speak French and English, and I have been driving since I was eighteen. My résumé is attached.

I should mention two things. First, I will be in Montreal for a family celebration from March 24 to 31 but would be happy to speak with you by video at any time during that week. Second, my contract requires me to give the hotel two months' notice, so I would not be free until the middle of May.

I must confess that I know very little about plants. My balcony is proof of that. I am, however, a quick learner.

One of my references, Alan Whitby, supervised me at the Belgrave until last year. The other, Rosa Klein, is my current manager. I would be grateful if you contacted her only after an interview, since I have not yet told her that I am applying.

Sincerely,
Mireille Fontaine""")], [
 ("readScanning","What is indicated about the position?","It involves working on weekends.",["It is a temporary job for the summer.","It requires a degree in gardening.","It includes free housing."],"Willingness to work most weekends from May to September. Tháng Năm đến tháng Chín chỉ là mùa làm cuối tuần."),
 ("readCrossReference","What qualification that is described as an advantage does Ms. Fontaine have?","The ability to speak two languages",["Experience in managing a hotel","A background in gardening","Training in photography"],"Quảng cáo: second language is an advantage. E-mail: I speak French and English. Về cây cối thì cô thừa nhận biết rất ít."),
 ("readCrossReference","What could be a problem with Ms. Fontaine's application?","She cannot begin on the advertised date.",["She missed the application deadline.","She does not have enough experience.","She failed to include any references."],"Công việc bắt đầu ngày 1/5, còn cô phải báo trước hai tháng nên giữa tháng Năm mới rảnh. Đơn gửi ngày 12/3 vẫn kịp hạn 15/3."),
 ("readCrossReference","Why does Ms. Fontaine most likely mention a video call?","She will be traveling when interviews are held.",["Her office is far from the garden.","She does not have a car at the moment.","Her manager would like to take part."],"Phỏng vấn vào tuần cuối tháng Ba, đúng lúc cô ở Montreal từ 24 đến 31/3."),
 ("readInference","What does Ms. Fontaine imply about Ms. Klein?","She is unaware of Ms. Fontaine's plans.",["She has recently left the Hotel Belgrave.","She recommended the job to Ms. Fontaine.","She will be on vacation in March."],"I have not yet told her that I am applying. Người đã thôi giám sát cô từ năm ngoái là Alan Whitby."),
]),
("p7l", [("notice", "Safety Recall: Calder Electric Kettles", """Calder Home is recalling two models of its electric kettle, the K20 and the K30, that were sold between January and August of this year. In a small number of cases, the handle has become loose when the kettle is full. No injuries have been reported.

If you own one of these kettles, please stop using it. The model number is printed on the bottom.

K20: We will send you a new handle, which can be attached in a few minutes with an ordinary screwdriver.
K30: The handle of this model cannot be replaced at home. Return the kettle to any Calder store for a new one, or for a full refund.

You do not need a receipt. Models sold before January have a different handle and are not affected."""),
("e-mail", "Kettle recall", """To: Calder Home Customer Service
From: Winston Adeyemi
Date: October 2

Hello,

I read your notice about the kettles this morning. I bought two of them in June, one for my kitchen and one for my office. The one at home is a K20, and the one at work is a K30.

My difficulty is with the second. The nearest Calder store is three hours away, and I do not have a car. Could I mail the kettle to you instead? I would like my money back rather than a new one, as my colleagues have already bought another.

As for the one at home, I hope that whatever you send is dark green. The body of the kettle is an unusual shade, and I would hate for it not to match.

Finally, my sister has a K20 as well, but she has owned it for at least two years. Should she be worried?

Winston Adeyemi""")], [
 ("readPurpose","What is the purpose of the notice?","To inform customers of a product defect",["To announce that a product has sold out","To introduce two new kettles","To explain how to clean a kettle"],"Recall vì tay cầm có thể bị lỏng."),
 ("readScanning","How can customers find out which model they own?","By looking at the base of the kettle",["By checking the date on a receipt","By visiting a Calder store","By measuring the handle"],"The model number is printed on the bottom: bottom được nói thành base."),
 ("readCrossReference","What will Calder Home most likely send to Mr. Adeyemi's home?","A replacement part",["A new kettle","A screwdriver","A store receipt"],"Ấm ở nhà là K20, và thông báo nói K20 được gửi tay cầm mới. Tua vít thì khách tự có."),
 ("readScanning","Why does Mr. Adeyemi want to mail an item?","It is hard for him to get to a store.",["He has lost the original box.","He needs a refund immediately.","The store will not accept it."],"The nearest store is three hours away, and I do not have a car."),
 ("readCrossReference","What is suggested about the kettle that belongs to Mr. Adeyemi's sister?","It is safe to use.",["It should be returned.","It is a different color from his.","It was bought at the same time as his."],"Ấm của chị em ông mua ít nhất hai năm trước, còn thông báo nói hàng bán trước tháng Một không bị ảnh hưởng."),
]),
("p7m", [("Web page", "The Foundry: Shared Workspace Memberships", """Drop-in: $120 per month. Ten visits a month, Monday to Friday, 9:00 A.M. to 6:00 P.M.
Regular: $220 per month. Unlimited visits, any day, 7:00 A.M. to 10:00 P.M. Includes two hours in a meeting room each month.
Resident: $390 per month. Your own desk and a locker, with access at any hour. Includes eight hours in a meeting room each month.

Additional time in a meeting room is $25 per hour. All memberships include high-speed Internet, coffee, and printing.

New members who pay for six months in advance receive the seventh month free."""),
("e-mail", "Joining the Foundry", """To: The Foundry
From: Ximena Paz
Date: August 20

Hello,

I am a freelance translator, and I would like to become a member from September 1. I have been working at my kitchen table for three years, and I have had enough of it.

I would come in about four days a week, mostly in the evenings, because my clients are in Asia. I do not need a desk of my own, and I never leave anything behind. I meet with a client in person only once a month or so, usually for an hour.

I would like to pay for six months at once. Is there also a quiet area? I sometimes record audio.

Ximena Paz"""),
("e-mail", "RE: Joining the Foundry", """To: Ximena Paz
From: Joel Hartmann, The Foundry
Date: August 21

Dear Ms. Paz,

Thank you for your interest. The membership you need is clear from your message, and I have attached the form for it. If you return it by August 28, your card will be ready on the first.

We have two soundproof booths on the second floor. They are free for all members, but they cannot be reserved, and they tend to be busy before lunch. I doubt that this will affect you.

I should also warn you that the elevator will be out of service until September 9. I hope that you do not mind the stairs.

Joel Hartmann""")], [
 ("readScanning","What do all of the memberships include?","The use of a printer",["Access on weekends","Time in a meeting room","A place to store belongings"],"All memberships include high-speed Internet, coffee, and printing. Gói Drop-in chỉ vào từ thứ Hai đến thứ Sáu."),
 ("readInference","What does Ms. Paz suggest about her current situation?","She is tired of working at home.",["She has recently changed careers.","She shares an office with a client.","She plans to move to Asia."],"Working at my kitchen table for three years, and I have had enough of it: chán làm việc ở bếp nhà mình."),
 ("readCrossReference","How much will Ms. Paz most likely pay per month?","$220",["$120","$195","$390"],"Bốn ngày một tuần là quá mười lượt, lại đến buổi tối nên gói Drop-in không hợp. Cô không cần bàn riêng nên không phải Resident.",2),
 ("readCrossReference","What will Ms. Paz most likely receive?","One month of membership at no charge",["A discount on meeting rooms","A locker on the second floor","A reserved recording booth"],"Cô trả trước sáu tháng, mà trang web tặng tháng thứ bảy cho thành viên mới. Phòng cách âm thì không đặt trước được."),
 ("readCrossReference","Why does Mr. Hartmann doubt that the booths will be too busy for Ms. Paz?","She plans to come in later in the day.",["She will use her own equipment.","She does not need to record anything.","She will not start until September 9."],"Phòng cách âm đông trước giờ trưa, còn cô chủ yếu đến buổi tối. Ngày 9/9 là lúc thang máy hoạt động lại."),
]),
("p7n", [("schedule", "Regional Teachers' Conference: Saturday, November 9", """9:00 A.M. Opening Remarks, Main Hall (Principal Ruth Adler)
9:30 A.M. Teaching with Maps, Room A (Colin Frost)
11:00 A.M. Science on a Small Budget, Room B (Dr. Neha Varma)
12:30 P.M. Lunch, Cafeteria
1:30 P.M. Music and Memory, Room A (Beatrix Lund)
3:00 P.M. Helping Shy Students Speak, Room B (Edmund Osei)

Room A seats 80, and Room B seats 40. Places are given in order of arrival."""),
("e-mail", "Saturday's session", """To: Ruth Adler
From: Neha Varma
Date: November 6

Dear Ruth,

I am sorry to do this to you so close to the day, but my daughter's graduation has been moved to Saturday morning. I could still be with you by one o'clock. Would it be possible to trade places with whoever is speaking right after lunch? I would be glad to call that person myself.

If we do trade, I would need to stay in the room that I was given, because the sinks there are essential for my experiments. I will bring everything else with me.

Again, my apologies.

Neha"""),
("online review", "Regional Teachers' Conference", """Posted by Graham Tull on November 11

This was my third year at the conference and easily the best. The highlight was Dr. Varma's session. She built a working water filter from a plastic bottle and some sand, and my students tried it for themselves this morning. My only complaint is that I nearly missed it. People were standing along the walls, and at least a dozen more were turned away at the door. Surely a talk like that belongs in the bigger room.

I also enjoyed Ms. Lund's talk, although a piano would have helped. She had to play everything from her phone.

Lunch was much improved. Thank you for listening to last year's comments!""")], [
 ("readScanning","Why does Dr. Varma ask for a change?","She has a family event to attend.",["She will be out of the country.","She needs more time to prepare.","She prefers to speak to a small group."],"My daughter's graduation has been moved to Saturday morning."),
 ("readCrossReference","With whom does Dr. Varma want to trade places?","Ms. Lund",["Mr. Frost","Ms. Adler","Mr. Osei"],"Whoever is speaking right after lunch: tra lịch thấy 1:30 là Beatrix Lund."),
 ("readCrossReference","What is most likely true about Room B?","It has running water.",["It is next to the cafeteria.","It contains a piano.","It is larger than Room A."],"Tiến sĩ Varma được xếp phòng B, và cô cần ở lại đó vì the sinks there. Phòng B chỉ có 40 chỗ."),
 ("readScanning","What does Mr. Tull criticize about Dr. Varma's session?","There was not enough space.",["It started later than scheduled.","The materials were too expensive.","It was too difficult for his students."],"Người đứng dọc tường, hơn chục người không vào được, nên phải ở phòng lớn hơn."),
 ("readInference","What is suggested about the conference organizers?","They made a change based on earlier feedback.",["They invited Mr. Tull to give a talk.","They plan to rent a different building.","They have held the event only three times."],"Lunch was much improved. Thank you for listening to last year's comments. Ba năm là số lần ông Tull tham dự."),
]),
("p7o", [("price list", "Halden Van Rental: Daily Rates", """Compact van (up to 6 cubic meters): $65
Standard van (up to 10 cubic meters): $85
Large van (up to 15 cubic meters): $110

Rates include 150 kilometers per day. Each additional kilometer costs $0.30.
Customers who rent for three days or more receive 10 percent off the daily rate.
A second driver may be added for $12 per rental.
Vans that are returned without a full tank are charged a $40 fuel fee."""),
("rental agreement", "Halden Van Rental: Agreement 7714", """Customer: Petra Novak, Novak Antiques
Vehicle: Standard van
Pickup: Thursday, June 5, 8:00 A.M.
Return: Friday, June 6, 6:00 P.M.
Drivers: Petra Novak, Simon Novak

Rental, 2 days at $85: $170
Second driver: $12
Total paid in advance: $182"""),
("e-mail", "Agreement 7714", """To: Halden Van Rental
From: Petra Novak
Date: June 9

Hello,

I have just seen a further charge of $70 on my card from last week's rental. Forty dollars of this is for fuel, and I have no argument with that. We were running late and did not have time to stop.

The rest, however, must be a mistake. It is described as a charge for 100 additional kilometers. We drove to an auction in Kelso and back, a total of 250 kilometers, as you can see from the photographs of the dashboard that I have attached. Perhaps someone calculated the allowance for one day only.

Apart from this, I was very pleased with the van. My brother and I will be moving a large collection in August, and we expect to need one for four days. I hope that this matter can be settled before then.

Petra Novak""")], [
 ("readCrossReference","What is the largest load that the van Ms. Novak rented can carry?","10 cubic meters",["6 cubic meters","15 cubic meters","150 cubic meters"],"Hợp đồng ghi Standard van, và bảng giá ghi loại này chứa tối đa 10 mét khối. 150 là số ki-lô-mét mỗi ngày.",1),
 ("readCrossReference","What is indicated about the van when it was returned?","Its tank was not full.",["It was a day late.","Its body was scratched.","It had been driven by only one person."],"Bà không phản đối khoản 40 đô tiền xăng, và bảng giá nói khoản này tính khi trả xe mà bình không đầy."),
 ("readCrossReference","Why does Ms. Novak believe that part of the charge is a mistake?","Her trip was within the distance allowed for two days.",["She had already paid for the additional kilometers.","She rented the van for fewer days than the bill shows.","She was promised a lower rate per kilometer."],"150 km mỗi ngày, hai ngày là 300 km, mà bà chỉ đi 250 km. Tính hạn mức một ngày thì mới dư 100 km."),
 ("readVocabInContext","In the e-mail, the word \"settled\" in paragraph 3 is closest in meaning to","resolved",["occupied","lowered","calmed"],"Settle a matter: giải quyết xong. Occupied là nghĩa định cư của settle."),
 ("readCrossReference","What will Ms. Novak most likely receive when she rents a van in August?","A reduced daily rate",["A larger van for the same price","A free second driver","Unlimited kilometers"],"Tháng Tám bà thuê bốn ngày, mà từ ba ngày trở lên được giảm 10 phần trăm."),
]),
]
