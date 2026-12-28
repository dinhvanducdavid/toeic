"""Writes the original Part 5, 6 and 7 packs to assets/packs/.

Test 1 is written out below, the others in test02_reading.py and so on. Part 5 of test 1 was
written straight into its pack.

Run: python3 tool/make_reading_packs.py
Each question: (skill, prompt, correct, [three distractors], explanation[, position]).
A position is given only where the order is fixed ([1]-[4], times, amounts);
the others are spread evenly over A-D.
"""
import json, pathlib, random
from collections import Counter

import test02_reading as two
import test03_reading as three
import test04_reading as four
import test05_reading as five

SLOTS = ["[1]", "[2]", "[3]", "[4]"]
def slot(n, sentence, why):
    prompt = ("In which of the positions marked [1], [2], [3], and [4] does the "
              f"following sentence best belong?\n\"{sentence}\"")
    return ("readSentencePlacement", prompt, SLOTS[n-1], [s for i, s in enumerate(SLOTS) if i != n-1], why, n-1)

PART6 = [
("p6a", [("e-mail", "Expense reporting", """To: All Regional Managers
From: Ingrid Solheim, Finance

Beginning on March 3, all travel expenses must be submitted through our new online portal, Ledgerline. Paper forms ___(131)___ after that date, so please send any outstanding receipts to the finance office before the end of February.

Ledgerline was selected because it flags incomplete entries before they are submitted. ___(132)___, reports should be approved in about three days rather than the two weeks that is typical now.

___(133)___. Each session lasts forty minutes and covers both submitting and approving reports. Managers who are unable to attend may watch a recording, which will be posted ___(134)___ the final session has ended.""")], [
 ("grammarTense","","will no longer be accepted",["are no longer accepting","had not been accepted","have not accepted"],"Sau ngày 3/3 là tương lai, và mẫu giấy được nhận chứ không tự nhận, nên cần tương lai bị động."),
 ("textCohesion","","As a result",["Even so","Otherwise","In contrast"],"Câu trước là nguyên nhân (hệ thống báo lỗi trước khi gửi), câu sau là kết quả (duyệt nhanh hơn)."),
 ("textInsertSentence","","Training will be offered online on February 18, 20, and 24",["Receipts must show the date and the amount paid","The finance office will move to the third floor in March","Several other portals were considered last year but proved too costly"],"Câu ngay sau mở đầu bằng Each session, nên câu cần chèn phải giới thiệu các buổi học."),
 ("grammarConjunction","","once",["unless","during","whereas"],"Phía sau là mệnh đề nên loại during. Bản ghi được đăng ngay khi buổi cuối kết thúc: once."),
]),
("p6b", [("article", "Bakery to Open Second Shop", """GRESHAM (April 9)—Hallworth Bakery, a family business known for its rye bread, will open a second location on Canal Street this summer. The new shop will occupy the former Linden Post Office, a building that ___(135)___ vacant for nearly six years.

Owner Teresa Hallworth said that the post office was not her first choice. ___(136)___. "Then I saw the high ceilings and the morning light," she said, "and I stopped looking anywhere else."

The renovation will preserve most of the building's original features, ___(137)___ its brass mailboxes and tiled floor. The shop will also have a seating area for thirty customers, something the original location has always ___(138)___.""")], [
 ("grammarTense","","has stood",["stands","will stand","standing"],"For nearly six years kéo dài đến hiện tại nên dùng hiện tại hoàn thành. Standing không làm động từ chính của mệnh đề that được."),
 ("textInsertSentence","","She had initially worried that it would be too expensive to heat",["The post office now operates from a building on Main Street","Its rye bread is still made from a recipe that is more than a century old","The grand opening attracted more than two hundred people"],"Câu trước nói đây không phải lựa chọn đầu tiên, câu sau bắt đầu bằng Then I saw. Ở giữa phải là lý do ban đầu bà còn ngần ngại. Lễ khai trương thì chưa diễn ra."),
 ("grammarWordForm","","including",["included","includes","inclusion"],"Cần giới từ để đưa ra ví dụ cho features. Includes sẽ thành động từ thứ hai không có liên từ."),
 ("vocabCollocation","","lacked",["missed","withheld","expired"],"Lack: không có. Bẫy là missed, vốn nghĩa là bỏ lỡ hoặc nhớ, không dùng cho việc một cửa hàng thiếu chỗ ngồi."),
]),
("p6c", [("notice", "Water Shutoff on October 12", """To the residents of Alder Court:

The water supply to the building will be shut off on Thursday, October 12, from 9:00 A.M. to approximately 2:00 P.M. The interruption is necessary ___(139)___ our contractor can replace two valves in the basement.

Please store enough water for drinking and cooking in advance. We also ask that you keep all taps fully closed while the water is off. ___(140)___.

When service is restored, the water may appear slightly cloudy. This is caused by air in the pipes and is ___(141)___ harmless. Simply let the cold tap run for a minute or two. If the cloudiness ___(142)___ into the evening, contact the management office and we will send someone to your apartment.""")], [
 ("grammarConjunction","","so that",["in order to","because of","as if"],"Phía sau là mệnh đề có can, chỉ mục đích: so that. In order to đi với động từ nguyên mẫu, because of đi với danh từ."),
 ("textInsertSentence","","Otherwise, a sink could overflow when the supply comes back on",["Bottled water was delivered to every floor of the building last week","The valves were last inspected by the city","Payment is due at the management office by Friday"],"Otherwise nối với yêu cầu khóa chặt vòi ở câu trước và nêu hậu quả nếu không làm theo."),
 ("grammarWordForm","","entirely",["entire","entirety","more entire"],"Bổ nghĩa cho tính từ harmless nên cần trạng từ."),
 ("vocabCollocation","","persists",["insists","resists","consists"],"Persist: kéo dài, vẫn còn. Ba từ kia chỉ giống về mặt chữ: khăng khăng, chống lại, bao gồm."),
]),
("p6d", [("letter", None, """Dear Mr. Okafor,

Thank you for your interest in the position of laboratory coordinator at Brightwell Analytics. We were impressed by your experience, and we would like to invite you to a second interview. ___(143)___ the first conversation, which was held by telephone, this meeting will take place at our Norwood campus.

You will meet with Dr. Lena Farkas, who ___(144)___ the laboratory since it opened, and with two members of her team. You will also be asked to give a ten-minute presentation on a project you have managed. ___(145)___. A projector and a laptop will be available in the room.

Please let us know by May 6 whether May 14 or May 15 would be more ___(146)___ for you. We will gladly reimburse your travel costs.

Sincerely,
Martin Yeo, Human Resources""")], [
 ("grammarPreposition","","Unlike",["Despite","Except","Among"],"Câu đối chiếu hai buổi: lần trước qua điện thoại, lần này gặp trực tiếp. Despite nghĩa là bất chấp, không dùng để so sánh."),
 ("grammarTense","","has directed",["directs","directed","is directing"],"Since it opened là dấu hiệu của hiện tại hoàn thành. Bẫy là directed vì opened ở quá khứ."),
 ("textInsertSentence","","Slides are welcome but not required",["Your presentation was well received by the team","Dr. Farkas will present her findings in June","The projector is currently being repaired"],"Nằm giữa bài thuyết trình và máy chiếu, câu về slide nối được cả hai. Bài thuyết trình chưa diễn ra, và máy chiếu thì có sẵn."),
 ("vocabCollocation","","convenient",["available","considerate","eligible"],"Ngày thì convenient for someone. Available for you là bẫy: người rảnh vào ngày đó mới là available."),
]),
]

SINGLE = [
("p7a", [("text message chain", None, """Dana Whitlock (8:12 A.M.)
Morning, Luis. I'm at the Fairview site with the tile samples, but the entrance is locked.

Luis Ferro (8:14 A.M.)
Did you try the one on Pell Street?

Dana Whitlock (8:15 A.M.)
That's where I am. A sign says no deliveries before 9:00.

Luis Ferro (8:17 A.M.)
That's new. Ms. Abara has to approve the tile today, or we lose our slot with the installers on Monday.

Dana Whitlock (8:18 A.M.)
I could leave the samples with the shop next door.

Luis Ferro (8:19 A.M.)
She'll have questions about the finish. I'd rather you were there.

Dana Whitlock (8:21 A.M.)
Fair enough. There's a café across the street.

Luis Ferro (8:22 A.M.)
Perfect. I'll tell her to expect you a little after 9:00.""")], [
 ("readScanning","Why is Ms. Abara's approval needed today?","An installation date could be lost.",["The price of the tile will increase.","Ms. Abara is about to leave on a business trip.","A supplier is going out of business."],"Lúc 8:17: phải duyệt hôm nay, or we lose our slot with the installers. Slot được diễn đạt lại thành installation date."),
 ("readInference","At 8:21 A.M., what does Ms. Whitlock most likely mean when she writes, \"There's a café across the street\"?","She will wait nearby until the site opens.",["She will leave the tile samples at the café instead.","She would like Mr. Ferro to join her.","She plans to hold the meeting there."],"Fair enough là đồng ý ở lại gặp cô Abara. Cổng mở lúc 9:00 nên quán cà phê là chỗ để chờ."),
]),
("p7b", [("advertisement", "Merrow Luggage: Repair, Don't Replace", """Every Merrow suitcase comes with a ten-year guarantee on its wheels, handles, and zippers. If one of them fails, bring the case to any Merrow store and we will fix it at no charge, usually while you wait. No receipt? No problem. The serial number inside the lining tells us when your case was sold.

Damage caused by airlines is not covered by the guarantee. However, we will prepare a free written estimate that you can submit to your carrier, and we will take 20 percent off the cost of the repair itself.

A case that is beyond repair may be traded in for 30 percent off a new one.""")], [
 ("readInference","What is indicated about the guarantee?","It can be used without proof of purchase.",["It must be registered on a Web site.","It covers damage that is caused by airlines.","It lasts as long as the customer owns the case."],"No receipt? No problem. Receipt được diễn đạt lại thành proof of purchase. Bảo hành có hạn mười năm và không gồm lỗi của hãng bay."),
 ("readScanning","What will Merrow do for a customer whose suitcase was damaged by an airline?","Supply a document to support a claim",["Contact the airline directly","Repair the suitcase for free","Lend the customer another suitcase for the trip"],"Free written estimate that you can submit to your carrier: bản báo giá để đòi hãng bay. Sửa chữa chỉ được giảm 20 phần trăm, không miễn phí."),
]),
("p7c", [("notice", "Parking at Hollis Medical Center", """From January 15, the upper level of Garage B will be closed for resurfacing. The work is expected to take six weeks.

During that time, staff members with blue permits should park in the lot on Ferris Road. A shuttle will leave the lot for the main entrance every ten minutes between 6:00 A.M. and 8:00 P.M. Those whose shifts end after 8:00 P.M. may request a temporary space in Garage A by writing to parking@hollis.example. These spaces are limited and will be assigned in the order in which requests are received.

Patients and visitors are not affected. The lower level of Garage B will remain reserved for them.""")], [
 ("readInference","Who would most likely write to the e-mail address provided?","An employee who works in the evening",["A visitor who cannot find a space","A driver of the shuttle","A patient who has an early appointment"],"Địa chỉ này dành cho người tan ca sau 8:00 P.M., khi xe đưa đón đã ngừng chạy."),
 ("readScanning","What is stated about Garage B?","Part of it will stay open during the work.",["It is being made larger.","It is normally used only by staff members.","It is closed on weekends."],"Chỉ tầng trên đóng cửa, tầng dưới vẫn dành cho bệnh nhân và khách."),
]),
("p7d", [("e-mail", "Order 40817", """To: Priya Raman
From: Castellan Office Supply
Date: August 7

Dear Ms. Raman,

Eleven of the twelve desk lamps you ordered on August 4 left our warehouse this morning and should reach you on August 9. The twelfth was found to have a cracked base when it was being packed, and we did not want to send it to you in that condition. A replacement is on its way from our Dayton facility and will be delivered separately by August 14.

You have been charged for eleven lamps only. We will bill you for the last one when it ships. If you would rather not wait, reply to this message and we will remove it from your order.

We apologize for the inconvenience and have waived the delivery fee for the entire order.

Castellan Customer Service""")], [
 ("readPurpose","What is the purpose of the e-mail?","To explain why an order will arrive in two parts",["To request payment for an earlier delivery","To announce that a product is no longer being made","To confirm that a returned item was received"],"Mười một đèn đến ngày 9/8, chiếc cuối đến riêng trước ngày 14/8. Phần tính tiền chỉ là chi tiết phụ."),
 ("readScanning","What is Ms. Raman told that she can do?","Cancel part of her order",["Select a different model","Collect an item in Dayton","Return the lamps for a refund"],"If you would rather not wait ... we will remove it from your order: bỏ chiếc đèn thứ mười hai."),
]),
("p7e", [("Web page", "Cole & Varga Translation: How We Work", """Every document we accept is handled by two people. A translator who specializes in the field prepares the text, and a second linguist then checks it against the original. Machine translation is never used without your written consent.

Quotes are based on the number of words in the source document, not in the translation, so the price you are given is the price you will pay. Standard jobs are returned within four business days. Urgent work can often be delivered within 24 hours, for a surcharge of 25 percent.

Certified translations, which courts and universities often require, carry the signature of a director and are sent by registered mail. Please allow two additional days for these.

New clients are asked to pay half of the fee in advance. After three completed orders, you may apply for a monthly account.""")], [
 ("readInference","What is suggested about the prices quoted by the company?","They do not change after the work is done.",["They depend on the length of the translation.","They are higher for clients who are new to the company.","They include a fee for a director's signature."],"The price you are given is the price you will pay, vì giá tính theo bản gốc. Tính theo bản dịch là bẫy, bài nói rõ là không."),
 ("readScanning","What is true about certified translations?","They take longer than other standard jobs.",["They are checked by a court official before delivery.","They cost 25 percent more.","They are delivered by e-mail."],"Two additional days. Mức 25 phần trăm là của việc gấp, và bản chứng thực gửi bằng thư bảo đảm."),
 ("readScanning","What can some returning clients do?","Ask to pay on a monthly basis",["Receive a lower rate","Choose the translator they work with","Skip the checking stage"],"After three completed orders, you may apply for a monthly account."),
]),
("p7f", [("article", "Quiet Crossing", """KESTREL BAY (June 2)—Passengers crossing Kestrel Bay next month may notice something missing: the noise. On July 1, Baylink Ferries will put the Halcyon, its first battery-powered vessel, into service on the twenty-minute route between Port Amory and Selby Island.

The Halcyon carries 150 passengers, roughly half as many as the diesel boats it will sail alongside. Marcus Oyelaran, Baylink's director of operations, said that the route was picked because it is short and because the dock at Port Amory was rebuilt two years ago with a power supply strong enough to charge the vessel between crossings. "At any of our other docks, we would have had to start from scratch," he said.

The trial will run through the end of October. Baylink will then decide whether to order two larger vessels for its busier Carrow route. Fares will not change during the trial, although passengers who wish to travel on the Halcyon itself must reserve a seat. Reservations are not needed on the company's other boats.""")], [
 ("readScanning","What is one reason that the route was chosen for the trial?","One of its docks already had suitable equipment.",["It is the company's busiest route.","Residents had complained about noise.","Its diesel boats were already due to be replaced."],"Bến Port Amory có sẵn nguồn điện đủ mạnh để sạc. Tuyến đông hơn là Carrow, không phải tuyến này."),
 ("readVocabInContext","In the article, the phrase \"start from scratch\" in paragraph 2 is closest in meaning to","build something completely new",["remove a damaged surface","begin a trip earlier","reduce the initial cost"],"Ở các bến khác chưa có nguồn điện nên phải làm lại từ đầu. Remove a damaged surface đánh lừa bằng nghĩa đen của scratch."),
 ("readScanning","What is true about the Halcyon?","It holds fewer people than the other boats on its route.",["It will replace all of the diesel boats in October.","It is more expensive to ride than the other boats are.","It will be moved to the Carrow route."],"150 khách, bằng khoảng một nửa tàu diesel. Giá vé không đổi, và tuyến Carrow sẽ dùng tàu khác lớn hơn."),
]),
("p7g", [("letter", None, """Dear Mr. Lindqvist,

Thank you for offering the Corrigan Museum your grandfather's collection of surveying instruments. — [1] —. Our curator, Dr. Amina Yusuf, examined the photographs you sent and believes that several of the pieces were made before 1850.

Before we can accept a gift of this size, our acquisitions committee must approve it. — [2] —. The committee meets four times a year, and its next meeting is on September 19. To prepare for it, Dr. Yusuf would like to see the instruments in person and could visit your home on any weekday in August. — [3] —.

I should mention that we cannot promise to place every item on permanent display. — [4] —. Items that are not on show are kept in climate-controlled storage, where researchers may view them by appointment.

Sincerely,
Paul Brandt, Director""")], [
 ("readPurpose","Why did Mr. Brandt write the letter?","To describe the next steps for a donation",["To request permission to use some photographs","To invite Mr. Lindqvist to join a museum committee","To announce the opening of an exhibition"],"Thư cảm ơn lời tặng hiện vật rồi nêu các bước: ủy ban duyệt, tiến sĩ Yusuf đến xem."),
 ("readInference","What is suggested about the instruments?","Some of them may not be shown to the general public.",["They have already been moved to the museum.","They were all made by the same company before 1850.","They were purchased by the museum."],"Cannot promise to place every item on permanent display. Chỉ several pieces được cho là làm trước 1850, không phải tất cả."),
 slot(3,"She would need about two hours to do so.","She phải là tiến sĩ Yusuf, và to do so là việc đến xem hiện vật, vừa nhắc ngay trước vị trí [3]."),
]),
("p7h", [("online chat discussion", None, """Rosa Iwu (1:02 P.M.)
Hi, both. The Hartman Hotel just called. A pipe burst in their ballroom, so we can't hold Friday's awards dinner there.

Ken Doyle (1:04 P.M.)
That's three days away. Did they offer anything else?

Rosa Iwu (1:05 P.M.)
Their rooftop terrace, free of charge and with the same menu. But it seats 80.

Mei Tanaka (1:07 P.M.)
We have 112 confirmed.

Ken Doyle (1:08 P.M.)
What about the Orchard Room at Bexley's? We used it for the spring reception.

Rosa Iwu (1:10 P.M.)
I tried them already. They have a wedding.

Mei Tanaka (1:12 P.M.)
Our own cafeteria holds 150. It isn't glamorous, but with the right lighting it might do. Would the hotel deliver the food?

Rosa Iwu (1:15 P.M.)
I just asked. They will, and they'll send their serving staff as well.

Ken Doyle (1:17 P.M.)
Then I'm sold. I'll book the lighting company we used last year.

Mei Tanaka (1:18 P.M.)
Guests need to hear about this today. I'll write to them as soon as Rosa has the hotel's agreement in writing.

Rosa Iwu (1:19 P.M.)
Give me ten minutes.""")], [
 ("readScanning","Why must the event be moved?","A room has been damaged.",["More guests are coming than had been expected.","The wrong date was reserved.","The menu was not satisfactory."],"A pipe burst in their ballroom: vỡ ống nước ở phòng tiệc."),
 ("readInference","Why is the rooftop terrace unsuitable?","It is too small.",["It is too expensive.","It has been reserved by someone else.","It is not suitable for serving food."],"Sân thượng có 80 chỗ mà 112 khách đã xác nhận. Phải ghép hai tin nhắn. Nơi đã có người đặt là Bexley's."),
 ("readInference","At 1:17 P.M., what does Mr. Doyle most likely mean when he writes, \"Then I'm sold\"?","He agrees to the use of the cafeteria.",["He has bought tickets to the dinner.","He wants the hotel to return a payment he made.","He has found a buyer for some equipment."],"I'm sold: tôi bị thuyết phục rồi. Anh đáp lại việc khách sạn chịu giao đồ ăn đến nhà ăn công ty."),
 ("readScanning","What will Ms. Tanaka do after Ms. Iwu receives a written agreement?","Notify the guests",["Call a lighting company","Visit the hotel","Order the food"],"I'll write to them, với them là guests. Việc gọi công ty ánh sáng là của anh Doyle."),
]),
("p7i", [("article", "Less on the Shelf", """Most retailers celebrate growth by adding space. Pell & Rowe has done the opposite. — [1] —. Last year the stationery chain cut the floor area of its fourteen stores by an average of one third, and sales rose by 9 percent.

The idea came from Nadia Pell, who succeeded her father as chief executive in 2021. While working shifts at the Dunmore branch, she noticed that customers often asked for help in finding items that were directly in front of them. "We thought we were offering choice," she says. "In fact, we were burying people." — [2] —.

Pell had her staff write down every question they were asked for a month, and the results were used to decide which products would stay. Of 6,000 items, 2,200 were dropped. — [3] —. The space that was freed has been rented to small businesses, among them a coffee bar, a picture framer, and a watch repairer, whose customers tend to wander in.

Not everyone was convinced. Two suppliers ended their contracts, and some longtime customers complained that their favorite inks had vanished. — [4] —. Pell's answer was a catalog of the missing items, which can be ordered at any branch and collected two days later. It now accounts for 4 percent of revenue.

Other chains have been in touch, but Pell warns them against copying her numbers. "Our list came from our customers," she says. "Yours has to come from yours.\"""")], [
 ("readPurpose","What is the article mainly about?","A company that did better by offering less",["A family that disagreed about how to run a business","A chain that moved its sales online","A supplier that opened its own stores"],"Câu mở đầu nêu ý chính: làm ngược lại việc mở rộng, và doanh số tăng 9 phần trăm."),
 ("readVocabInContext","In the article, the word \"burying\" in paragraph 2 is closest in meaning to","overwhelming",["hiding","ignoring","disappointing"],"Quá nhiều hàng khiến khách choáng ngợp. Hiding là nghĩa đen của bury, nhưng ở đây tân ngữ là người, không phải hàng hóa."),
 ("readScanning","What is stated about the catalog?","It was created in response to complaints.",["It is mailed to the homes of longtime customers.","It lists products made by the tenants.","It produces most of the company's revenue."],"Khách phàn nàn mất loại mực yêu thích, và Pell's answer was a catalog. Nó chỉ chiếm 4 phần trăm doanh thu."),
 slot(2,"She decided to find out exactly what was confusing them.","She là Nadia Pell, them là people trong câu trích dẫn ngay trước. Câu sau vị trí [2] kể cách bà tìm hiểu: cho nhân viên ghi lại mọi câu hỏi."),
]),
("p7j", [("e-mail", "Packaging line findings", """To: Harriet Boone
From: Tomas Reyes
Date: November 12

Dear Ms. Boone,

Thank you for giving my team access to the Wexford plant last week. A full report will follow by November 30, but there is one matter that I would prefer not to leave until then.

As you know, we were asked to find out why the second packaging line stops so often. We had expected to find worn parts. In fact, the machinery is in excellent shape, and your maintenance crew deserves credit for that. The stoppages are concentrated in the first forty minutes after each shift change. Operators coming on duty do not know what settings the previous crew was using, so they return the machine to its default values and adjust it again from there.

A simple log sheet kept beside the machine would probably eliminate most of the problem. We tried this informally with two crews on Thursday and Friday, and the line stopped twice a day rather than the usual nine or ten times. Two days is far too short a period to prove anything, so I suggest that all crews use the sheet for the rest of the month. That would also give us solid figures for the report.

I realize that replacing the line is on the agenda for your board meeting on November 20. You may wish to postpone that item. I would be glad to join by phone if it would help to have me explain what we found.

Regards,
Tomas Reyes
Reyes Process Consulting""")], [
 ("readPurpose","Why did Mr. Reyes write to Ms. Boone before finishing the report?","To share a finding that may affect an upcoming decision",["To ask for more time to complete the report","To request permission for another visit to the plant","To correct an error in an earlier message"],"Lý do nằm ở đoạn cuối: hội đồng sắp bàn việc thay dây chuyền ngày 20/11, trước khi có báo cáo ngày 30/11."),
 ("readScanning","According to the e-mail, what causes the stoppages?","Information is not passed on between crews.",["Worn parts are not replaced in time.","Operators are asked to work shifts that are too long.","The maintenance crew is too small."],"Ca sau không biết ca trước dùng cài đặt nào. Worn parts là điều nhóm tưởng sẽ thấy nhưng không đúng."),
 ("readInference","What is implied about the test on Thursday and Friday?","Its results were encouraging but not conclusive.",["It involved all of the crews.","It was carried out at the request of Ms. Boone.","It interrupted production more than usual."],"Số lần dừng giảm từ chín, mười xuống hai, nhưng two days is far too short a period to prove anything."),
 ("readInference","What does Mr. Reyes suggest about the packaging line?","It may not need to be replaced.",["It has not been maintained properly by the crew.","It should be moved to another plant.","It should not be used until December."],"Máy còn rất tốt và lỗi có thể khắc phục bằng tờ ghi chép, nên ông khuyên hoãn mục thay dây chuyền."),
]),
]

MULTI = [
("p7k", [("Web page", "Northgate Business Center: Autumn Evening Courses", """All courses run for six weeks, from 6:30 to 8:30 P.M., beginning the week of September 8.

Course A: Negotiation Basics
Mondays, Room 4. Instructor: Helen Marsh. $180

Course B: Financial Statements for Managers
Tuesdays, Room 2. Instructor: Omar Siddiqui. $220

Course C: Writing for the Web
Wednesdays, Room 4. Instructor: Julia Kemp. $160

Course D: Advanced Negotiation
Thursdays, Room 7. Instructor: Helen Marsh. $240

Course D is open only to those who have completed Course A or who can show equivalent experience.

Companies that enroll three or more employees in the same course receive 15 percent off the fee for each. Enrollment closes on August 29. After that date, fees cannot be refunded, but a place may be transferred to a colleague."""),
("e-mail", "Change of participant", """To: Northgate Business Center
From: Victor Lam, Dorsey Instruments
Date: September 3

Hello,

In August I enrolled four members of my sales team in your Thursday course. One of them, Carla Nunes, has just been assigned to a project abroad and will be away until December. I would like Stefan Weiss to take her place. Mr. Weiss has not taken a course with you before, but he spent five years negotiating contracts with suppliers at his previous company. I can send you a letter from his former manager if you need one.

Could you also tell me whether the sessions are recorded? Two of the participants will miss the class on October 2 because of a trade fair.

Victor Lam""")], [
 ("readScanning","What do all four courses have in common?","They last for the same number of weeks.",["They are held in the same room.","They are taught by the same instructor.","They cost the same amount."],"All courses run for six weeks. Phòng, giảng viên và học phí đều khác nhau."),
 ("readCrossReference","What did Dorsey Instruments most likely receive?","A reduced fee for each participant",["A refund for one participant","A free place in a course of its choice","A set of recorded classes"],"E-mail: bốn người cùng một khóa. Trang web: từ ba người trở lên được giảm 15 phần trăm mỗi người."),
 ("readCrossReference","Why does Mr. Lam mention Mr. Weiss's previous job?","To show that he meets an entry requirement",["To recommend him as an instructor for a course","To explain why he will miss a class","To request a different course for him"],"Khóa thứ Năm là Course D, chỉ nhận người đã học Course A hoặc có kinh nghiệm tương đương. Anh Weiss chưa học khóa nào."),
 ("readCrossReference","What is true about the fee paid for Ms. Nunes?","It can no longer be refunded.",["It was paid after the deadline.","It can be put toward the cost of a later course.","It was higher than her colleagues' fees."],"E-mail gửi ngày 3/9, sau hạn 29/8, nên không hoàn tiền được mà chỉ chuyển chỗ."),
 ("readInference","What does Mr. Lam want to know?","Whether absent participants can watch a class later",["Whether a class can be moved to another date","How he can pay for one additional participant","Where a trade fair will be held"],"Ông hỏi buổi học có được ghi lại không, vì hai người sẽ vắng ngày 2/10."),
]),
("p7l", [("online review", "Solano Air Purifier S3", """Reviewed by Brigitte Faure on March 14
Rating: 3 out of 5

I bought the S3 for the waiting room of my dental practice, which is about 35 square meters. It is as quiet as promised, even on the highest setting, and patients have commented on how fresh the room feels. Setting it up took five minutes.

My reservations concern the filter. The product page says that it lasts six months, but the warning light came on after just ten weeks. A replacement costs $45, so this is not a small matter. I also wish the light were easier to see. It is on the back, and I noticed it only because I was cleaning behind the unit.

I would have given five stars otherwise, and I haven't ruled out buying a second one for the treatment room."""),
("online response", "Reply from Solano Customer Care", """March 16

Dear Ms. Faure,

Thank you for such a balanced review. The six-month figure assumes that the purifier is used for about eight hours a day in a room of up to 25 square meters. In a larger space, the fan works harder and the filter fills sooner. For a room like yours, we recommend the S5, which is designed for up to 50 square meters and has a filter that lasts a full year.

Our records show that you are still within the 90-day exchange period, so we would be happy to swap your S3 for an S5. You would pay only the difference in price.

You are right about the light. Several customers have made the same point, and on the models that go on sale this summer, it will be on the front panel. In the meantime, our free app can alert you when the filter needs to be changed.""")], [
 ("readScanning","What does Ms. Faure like about the S3?","How little noise it makes",["How long its filter lasts","How much it costs","How visible its warning light is"],"As quiet as promised. Bộ lọc và vị trí đèn là hai điều bà chê."),
 ("readVocabInContext","In the review, the phrase \"ruled out\" in paragraph 3 is closest in meaning to","decided against",["looked into","paid for","put off"],"Rule out: loại bỏ khả năng. Haven't ruled out buying: vẫn có thể mua thêm."),
 ("readCrossReference","Why did Ms. Faure's filter most likely need to be changed early?","Her waiting room is too large for the S3.",["Her purifier runs all night.","She installed the filter incorrectly.","She did not clean the back of the unit often enough."],"Phòng của bà rộng 35 mét vuông, còn S3 tính cho phòng tối đa 25 mét vuông."),
 ("readScanning","What does Solano offer to do for Ms. Faure?","Exchange her unit for another model",["Send her a replacement filter for free","Return the full purchase price","Repair the warning light"],"Swap your S3 for an S5, bà chỉ trả phần chênh lệch."),
 ("readCrossReference","What is suggested about the models that go on sale this summer?","They will address one of Ms. Faure's complaints.",["They will cost less than the S3.","They will not need filters.","They will be designed mainly for use in medical offices."],"Bà phàn nàn đèn ở phía sau, còn mẫu mới đặt đèn ở mặt trước."),
]),
("p7m", [("Web page", "Juniper Catering: Lunch Packages", """Garden: sandwiches, green salad, and fruit. $14 per person
Harvest: two hot dishes, salad, and dessert. $21 per person
Summit: three hot dishes, salad, and dessert, served at the table by our staff. $32 per person

Vegetarian dishes can be substituted in any package at no extra cost.

Orders must be placed at least three business days in advance. Delivery is free within the city limits; a $25 fee applies elsewhere. Orders for more than 40 guests receive a 10 percent discount."""),
("e-mail", "Lunch on April 9", """To: Juniper Catering
From: Gwen Abbott, Larkfield Pharma
Date: Monday, April 6

Hello,

I would like to order lunch for 30 people on Thursday, April 9. We are holding a training day, and there are only 45 minutes for lunch, so people will need to serve themselves. Even so, I would like them to have something hot. Eight of the guests are vegetarians.

Could you deliver the food to 200 Quarry Road in Millbrook by 11:45 A.M.?

I know that this is short notice. I would have written last week, but the number of participants was not settled until this morning.

Gwen Abbott"""),
("invoice", "Juniper Catering: Invoice 2291", """Date: April 9
Client: Larkfield Pharma

Harvest package, 30 at $21.00: $630.00
Delivery: $25.00
Total: $655.00
Payment is due within 14 days.

Note: We are sorry that the desserts were left out of your delivery. A credit of $60 will be applied to your next order.""")], [
 ("readScanning","Why did Ms. Abbott not place her order sooner?","The size of the group was uncertain.",["The date of the event had changed.","She had been away from the office for a week.","She was waiting for a menu."],"The number of participants was not settled until this morning."),
 ("readCrossReference","Why was the Summit package most likely unsuitable for Ms. Abbott's event?","It is served by waitstaff.",["It cannot be made vegetarian.","It is only for groups of more than 40 people.","It does not include hot food."],"Bà cần khách tự lấy đồ ăn vì chỉ có 45 phút, còn gói Summit được phục vụ tại bàn. Gói nào cũng đổi sang món chay được."),
 ("readCrossReference","What is suggested about Ms. Abbott's order?","It was placed just before the deadline.",["It qualified for a discount.","It was changed after April 6.","It was sent to the wrong address at first."],"Đặt thứ Hai cho thứ Năm là vừa đúng ba ngày làm việc. 30 khách chưa đủ để được giảm giá."),
 ("readCrossReference","What is suggested about Millbrook?","It is outside the city limits.",["It is where Juniper Catering is based.","It has several other catering companies.","It cannot be reached before noon."],"Hóa đơn có phí giao 25 đô, mà trang web nói phí này chỉ tính khi giao ngoài thành phố."),
 ("readScanning","What does the note on the invoice indicate?","Part of the meal was not delivered.",["A payment was received late.","Some of the food arrived cold.","The total amount was calculated incorrectly."],"The desserts were left out of your delivery."),
]),
("p7n", [("announcement", "Riverside Storefront Grants", """The Riverside Business Association is accepting applications from shops and restaurants that wish to improve the outside of their premises. Grants of up to $8,000 will cover half the cost of approved work, including signs, lighting, painting, and windows. Work inside the building is not eligible.

Applicants must have operated in the Riverside district for at least two years and must submit estimates from two licensed contractors. Applications, including both estimates, are due on May 1. Decisions will be announced on June 1, and all work must be completed by October 31."""),
("e-mail", "Storefront grant", """To: Lucia Benedetti, Riverside Business Association
From: Andre Kowalski
Date: April 14

Dear Ms. Benedetti,

I own Kowalski Frames on Weir Street, and I intend to apply for a storefront grant. I would like to replace the front windows ($5,000), put up a new sign ($3,000), and refinish the wooden floor in the showroom ($4,000).

I have estimates from Pryor Construction, but the second company I contacted cannot visit until May 4. Would it be possible to send its estimates late?

Also, the shop has been at this address only since last September. Before that, I was on Dock Street, four blocks away, for eleven years. I hope that this is not a problem.

Andre Kowalski"""),
("e-mail", "RE: Storefront grant", """To: Andre Kowalski
From: Lucia Benedetti
Date: April 15

Dear Mr. Kowalski,

Your move is not an issue, since both addresses are in the district. As for the estimates, the committee cannot make exceptions, but the attached list includes several contractors who can usually visit within a week. I would also encourage you to look again at the rules before you fill in the form, as one of your three projects does not qualify.

One more suggestion: the committee likes to see photographs of the current storefront. They are not required, but nearly all of last year's successful applications included them.

Lucia Benedetti""")], [
 ("readPurpose","What are the grants intended to support?","Improvements to the exterior of businesses",["The opening of new businesses","Training for local contractors","The relocation of existing shops to Riverside"],"Improve the outside of their premises. Outside được diễn đạt lại thành exterior."),
 ("readCrossReference","Which of Mr. Kowalski's projects does Ms. Benedetti refer to as ineligible?","The refinishing of the floor",["The replacement of the front windows","The installation of the sign","The painting of the walls"],"Sàn phòng trưng bày nằm bên trong, mà thông báo ghi work inside the building is not eligible."),
 ("readCrossReference","What is the largest amount that Mr. Kowalski could receive for his planned work?","$4,000",["$6,000","$8,000","$12,000"],"Chỉ cửa sổ và biển hiệu hợp lệ: 5.000 + 3.000 = 8.000 đô, tài trợ một nửa là 4.000. Chọn 6.000 là quên loại sàn, chọn 8.000 là lấy mức trần.",0),
 ("readCrossReference","Why is Mr. Kowalski's move not a problem?","He has been in Riverside longer than the required period.",["He moved before the grants were announced.","His new shop is larger than the old one.","His moving costs were covered in full by the association."],"Cả hai địa chỉ đều trong khu, nên mười một năm ở Dock Street được tính vào yêu cầu tối thiểu hai năm."),
 ("readInference","What does Ms. Benedetti imply about photographs?","They may improve an applicant's chances.",["They must be taken by a professional photographer.","They were required last year.","They will be displayed at the association."],"Không bắt buộc, nhưng gần như mọi hồ sơ thành công năm ngoái đều có."),
]),
("p7o", [("itinerary", "Prepared by Crestway Travel for Yolanda Pierce", """Tuesday, May 12
Train 308. Departs Averton 7:40 A.M., arrives Bellmont 10:55 A.M.
Hotel Marlowe, Bellmont. Two nights, check-in from 3:00 P.M.

Thursday, May 14
Train 315. Departs Bellmont 4:10 P.M., arrives Averton 7:25 P.M.

Train tickets can be changed free of charge up to 24 hours before departure. After that, a $30 fee applies."""),
("notice", "Norrland Rail: Service Changes, May 11–15", """Because of track work near Colby, trains numbered 300 to 310 will leave Averton 35 minutes earlier than scheduled. Arrival times will not change.

Trains numbered 311 to 320 will not run on May 14. Passengers holding tickets for these trains may travel on any other service on the same day or the following day at no extra charge.

Regular service will resume on May 16."""),
("e-mail", "My trip to Bellmont", """To: Devon Shaw, Crestway Travel
From: Yolanda Pierce
Date: May 8

Hi Devon,

I have just seen the notice from Norrland Rail. The change on Tuesday is no trouble. I'm an early riser, and my first meeting is still at 1:00 P.M.

Thursday is a different story. My client had invited me to dinner that evening, and I was going to have to say no. Now I think I'll accept and return on Friday morning instead. Could you book me on the first train and add a night at the Marlowe? If it is full, anywhere else within walking distance of the Dalby Building will do, since that is where all my meetings are.

Thanks,
Yolanda""")], [
 ("readScanning","What is the reason for the service changes?","Work is being done on a railway line.",["A new timetable is being introduced this month.","There is a shortage of train crews.","Bad weather has been forecast."],"Because of track work near Colby."),
 ("readCrossReference","What time will Ms. Pierce's train leave Averton on May 12?","7:05 A.M.",["7:40 A.M.","8:15 A.M.","10:55 A.M."],"Tàu 308 nằm trong nhóm 300–310, khởi hành sớm 35 phút: 7:40 thành 7:05. Chọn 8:15 là cộng nhầm.",0),
 ("readCrossReference","What is suggested about Ms. Pierce's train trip on Friday?","It will not cost her anything extra.",["It will take longer than her original trip.","It will be on train 315.","It will begin in the afternoon."],"Tàu 315 bị hủy ngày 14/5, và hành khách được đi chuyến khác cùng ngày hoặc hôm sau không mất thêm tiền."),
 ("readInference","What does Ms. Pierce imply about the dinner?","The cancellation of her train made it possible to attend.",["It was first planned for Friday.","It will be held at the hotel where Ms. Pierce is staying.","She would like Mr. Shaw to reserve a table."],"Trước đó bà định từ chối vì phải về tối thứ Năm. Tàu bị hủy nên bà ở lại và nhận lời."),
 ("readInference","What is most likely true about the Hotel Marlowe?","It is close to the Dalby Building.",["It is owned by the Crestway Travel agency.","It is fully booked on May 14.","It is next to the train station."],"Anywhere else within walking distance: từ else cho thấy khách sạn Marlowe cũng nằm trong khoảng cách đi bộ."),
]),
]

def build(pack_id, title, notes, part, first, sets, seed):
    rng = random.Random(seed)
    flat = [q for _, _, qs in sets for q in qs]
    fixed = Counter(q[5] for q in flat if len(q) > 5)
    pool = []
    count = fixed.copy()
    for _ in range(len(flat) - sum(fixed.values())):
        low = min(range(4), key=lambda i: (count[i], rng.random()))
        count[low] += 1; pool.append(low)
    # Reshuffle until no letter repeats more than twice in a row.
    while True:
        rng.shuffle(pool)
        it = iter(pool)
        seq = [q[5] if len(q) > 5 else next(it) for q in flat]
        if all(len(set(seq[i:i+3])) > 1 for i in range(len(seq)-2)): break
    number, questions, stimuli = first, [], []
    for sid, passages, qs in sets:
        if passages:
            stimuli.append({"id": sid, "passages": [
                {"kind": k, **({"heading": h} if h else {}), "body": b} for k, h, b in passages]})
        text = "\n".join(b for _, _, b in passages)
        for q in qs:
            skill, prompt, ok, bad, why = q[:5]
            choices = list(bad); choices.insert(seq[number-first], ok)
            assert len(set(choices)) == 4, number
            if part == 6: assert text.count(f"___({number})___") == 1, number
            if '"' in prompt and skill != "readSentencePlacement":
                assert prompt.split('"')[1] in text, prompt
            if skill == "readSentencePlacement":
                assert all(text.count(s) == 1 for s in SLOTS), number
            if part == 5: assert prompt.count("-------") == 1, number
            questions.append({"number": number, "part": part, "skill": skill, **({"stimulus": sid} if passages else {}),
                "prompt": prompt, "choices": choices, "correct": seq[number-first], "explanation": why})
            number += 1
    pack = {"id": pack_id, "title": title, "author": "Nội dung gốc của ứng dụng", "notes": notes,
            **({"stimuli": stimuli} if stimuli else {}), "questions": questions}
    out = pathlib.Path(__file__).parent.parent / "assets/packs" / (pack_id.replace("-", "_") + ".json")
    out.write_text(json.dumps(pack, ensure_ascii=False, indent=1) + "\n")
    longest = sum(len(q["choices"][q["correct"]]) > max(len(c) for i, c in enumerate(q["choices"]) if i != q["correct"]) for q in questions)
    print(pack_id, first, number-1, dict(sorted(Counter(seq).items())), f"đáp án dài nhất: {longest}/{len(questions)}")

NOTE = "Tự soạn theo dạng đề thật. Độ khó chưa được hiệu chuẩn với đề thật."
build("part6-advanced-01", "Part 6 nâng cao · Bộ 1", NOTE, 6, 131, PART6, 1)
build("part7-single-01", "Part 7 · Đoạn đơn · Bộ 1", NOTE, 7, 147, SINGLE, 2)
build("part7-multi-01", "Part 7 · Đoạn kép và ba · Bộ 1", NOTE, 7, 176, MULTI, 3)
for n, t in enumerate([two, three, four, five], 2):
    seed = 10 * (n - 1)
    build(f"part5-advanced-{n:02}", f"Part 5 nâng cao · Bộ {n}", NOTE, 5, 101, [(None, [], t.PART5)], 4 + seed)
    build(f"part6-advanced-{n:02}", f"Part 6 nâng cao · Bộ {n}", NOTE, 6, 131, t.PART6, 1 + seed)
    build(f"part7-single-{n:02}", f"Part 7 · Đoạn đơn · Bộ {n}", NOTE, 7, 147, t.SINGLE, 2 + seed)
    build(f"part7-multi-{n:02}", f"Part 7 · Đoạn kép và ba · Bộ {n}", NOTE, 7, 176, t.MULTI, 3 + seed)
