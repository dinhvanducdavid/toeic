"""Test 3, Reading: the words only. make_reading_packs.py builds the packs."""

SLOTS = ["[1]", "[2]", "[3]", "[4]"]
def slot(n, sentence, why):
    prompt = ("In which of the positions marked [1], [2], [3], and [4] does the "
              f"following sentence best belong?\n\"{sentence}\"")
    return ("readSentencePlacement", prompt, SLOTS[n-1], [s for i, s in enumerate(SLOTS) if i != n-1], why, n-1)

PART5 = [
 ("vocabCollocation","Ferry service to the island has been ------- until further notice because of high winds.","suspended",["expired","prevented","resigned"],"Suspend a service: tạm ngừng. Cụm until further notice (cho đến khi có thông báo mới) cho thấy chỉ là tạm thời."),
 ("grammarWordForm","The ------- route would cut the journey between the two cities by twenty minutes.","proposed",["proposing","proposal","proposes"],"Tuyến đường được đề xuất nên dùng quá khứ phân từ làm tính từ. Would cho thấy tuyến này chưa có."),
 ("grammarConjunction","------- having worked abroad for a decade, Mr. Ono is not comfortable speaking English.","Despite",["Although","Because","Even"],"Having worked là danh động từ nên cần giới từ. Although phải có chủ ngữ và động từ chia thì theo sau."),
 ("grammarTense","By the time the inspectors arrived, the staff ------- the entire kitchen.","had cleaned",["has cleaned","will have cleaned","cleans"],"By the time + quá khứ đơn: việc xong trước đó dùng quá khứ hoàn thành."),
 ("vocabCollocation","The company has earned a ------- for responding to complaints within the hour.","reputation",["popularity","publicity","regard"],"Earn a reputation for something: có tiếng về điều gì. Popularity đi với among hoặc with."),
 ("grammarPreposition","Production is running two weeks ------- schedule because of a shortage of parts.","behind",["below","after","under"],"Cụm cố định: behind schedule, trái nghĩa với ahead of schedule."),
 ("grammarPronoun","The two printers look alike, but one is considerably faster than -------.","the other",["another","others","each other"],"Chỉ có hai chiếc, nên chiếc còn lại là the other. Another dùng khi còn từ hai cái trở lên."),
 ("vocabCollocation","Please ------- from using mobile phones while the recording is in progress.","refrain",["avoid","resist","restrict"],"Chỉ refrain đi với from + V-ing. Avoid và resist đi thẳng với V-ing, không có from."),
 ("grammarConjunction","Keep your receipt ------- you need to return the item.","in case",["in spite of","so as to","rather than"],"In case + mệnh đề: phòng khi. In spite of đi với danh từ, so as to đi với động từ nguyên mẫu."),
 ("grammarWordForm","Ms. Sato's ------- in the negotiations was crucial to their success.","involvement",["involved","involve","involving"],"Sau sở hữu cách cần danh từ làm chủ ngữ của was."),
 ("vocabCollocation","Any changes to the itinerary will be ------- to all participants by e-mail.","communicated",["informed","notified","advised"],"Communicate something to someone. Ba từ kia lấy người làm tân ngữ: inform someone of something."),
 ("grammarTense","The documents ------- by the legal department are now ready to be signed.","reviewed",["were reviewed","have reviewed","reviewing"],"Động từ chính là are nên chỗ trống là mệnh đề quan hệ rút gọn dạng bị động: (which were) reviewed. Were reviewed sẽ thành hai động từ chính."),
 ("grammarConjunction","The seminar was canceled not because enrollment was low ------- because the speaker was ill.","but",["or","and","so"],"Cấu trúc not A but B: không phải vì A mà vì B."),
 ("grammarPreposition","------- request, the hotel will provide a crib at no additional charge.","Upon",["Over","Through","Among"],"Cụm cố định: upon request, khi có yêu cầu."),
 ("vocabCollocation","Demand for electric bicycles has grown ------- over the past two years.","steadily",["tightly","firmly","densely"],"Grow steadily: tăng đều đặn. Firmly và tightly tả độ chắc, densely tả mật độ."),
 ("grammarWordForm","As a ------- of the award, Mr. Bielak will be invited to a ceremony in Geneva.","recipient",["receipt","receiving","reception"],"Cần danh từ chỉ người: người nhận. Receipt là hoá đơn, reception là buổi tiếp đón hoặc quầy lễ tân."),
 ("grammarPronoun","------- who arrives after the doors have closed will be asked to wait in the lobby.","Anyone",["Those","Whoever","They"],"Arrives số ít nên loại Those. Whoever đã gồm sẵn nghĩa anyone who, không đứng trước who nữa."),
 ("grammarConjunction","The wording of the contract seems clear; -------, the two sides have interpreted it differently.","nevertheless",["otherwise","therefore","moreover"],"Rõ ràng mà vẫn hiểu khác nhau: quan hệ tương phản. Therefore chỉ kết quả, moreover là bổ sung cùng chiều."),
 ("grammarTense","If the supplier ------- us sooner, we could have found another source.","had notified",["notified","would notify","has notified"],"Vế chính could have found là câu điều kiện loại ba, nên vế if dùng quá khứ hoàn thành."),
 ("vocabCollocation","The hotel is ------- located between the airport and the business district.","conveniently",["eventually","mutually","respectively"],"Conveniently located: ở vị trí thuận tiện. Respectively là lần lượt theo thứ tự, cần hai danh sách tương ứng."),
 ("grammarPreposition","The results of the latest trial are consistent ------- those of earlier studies.","with",["to","for","as"],"Cụm cố định: consistent with, nhất quán với."),
 ("grammarWordForm","The assembly instructions must be followed ------- to prevent damage to the device.","precisely",["precise","precision","preciseness"],"Bổ nghĩa cho động từ bị động be followed nên cần trạng từ."),
 ("grammarConjunction","------- you register online or in person, the fee is the same.","Whether",["Either","If","Neither"],"Whether A or B, + mệnh đề: dù A hay B. Either ... or không nối được một mệnh đề phụ với mệnh đề chính."),
 ("vocabCollocation","Applicants for the position must have a thorough ------- of current safety regulations.","grasp",["grip","catch","hold"],"A thorough grasp of: nắm vững, hiểu thấu đáo. Grip và hold là cầm nắm hoặc kiểm soát, không đi với thorough."),
 ("grammarPreposition","The package was delivered to the wrong address ------- mistake.","by",["in","for","with"],"Cụm cố định: by mistake, do nhầm lẫn."),
 ("grammarWordForm","The lecture was so ------- that several people asked for a recording of it.","fascinating",["fascinated","fascination","fascinate"],"Bài giảng gây ra cảm giác nên dùng đuôi -ing. Fascinated tả người nghe."),
 ("grammarTense","Neither the manager nor her assistants ------- aware of the change to the schedule.","were",["was","is","has been"],"Neither A nor B: động từ chia theo danh từ gần nhất là assistants, số nhiều."),
 ("grammarPronoun","The company moved its headquarters to Leeds, ------- it already had a factory.","where",["which","that","there"],"Mệnh đề sau đã đủ chủ ngữ và tân ngữ nên cần trạng từ quan hệ. There không nối được hai mệnh đề."),
 ("grammarConjunction","------- the new software was installed, the office has not experienced a single failure.","Since",["Until","While","Unless"],"Has not experienced là hiện tại hoàn thành, đi với mốc bắt đầu: since + quá khứ đơn."),
 ("vocabCollocation","The mayor thanked the volunteers for their ------- to the restoration project.","dedication",["addiction","restriction","attraction"],"Dedication to: sự tận tâm. Addiction to là nghiện, attraction to là bị thu hút."),
]

PART6 = [
("p6a", [("memo", "Quiet rooms", """To: All Employees
From: Beatriz Salgado, Facilities
Date: August 3

Two former storage rooms on the second floor have been turned into quiet rooms. They are intended for work that requires concentration, such as writing or checking figures, and ___(131)___ for up to two hours at a time.

Reservations can be made on the company calendar. ___(132)___. If you finish early, please cancel the remaining time so that a colleague can use the room.

Telephone calls and meetings are not permitted in either room, ___(133)___ brief. The small booths beside the elevators are available for that ___(134)___.""")], [
 ("grammarTense","","may be reserved",["may reserve","reserving","had been reserved"],"They là hai căn phòng, tức là được đặt nên cần bị động. Phòng đang dùng được nên không lùi về quá khứ hoàn thành."),
 ("textInsertSentence","","No one may hold more than one booking at a time",["The old storage rooms will be cleared out next month","Each of the calls lasted no longer than five minutes","The calendar for next year has not been printed yet"],"Câu trước nói về đặt phòng, câu chèn thêm quy định đặt phòng. Phòng kho thì đã sửa xong rồi."),
 ("grammarConjunction","","however",["despite","whatever","so"],"However + tính từ: dù ngắn đến đâu. Despite cần danh từ, còn whatever đi với danh từ hoặc mệnh đề."),
 ("vocabCollocation","","purpose",["reason","cause","result"],"Available for that purpose: dùng cho mục đích đó, tức gọi điện và họp. For that reason nghĩa là vì lý do đó."),
]),
("p6b", [("advertisement", "Harbor Street Cinema: Rent a Screen", """Planning a birthday or a company celebration? Harbor Street Cinema now rents out its smallest theater for private events. The room ___(135)___ forty guests in comfortable armchairs, and the screen can show anything from a classic film to your own home videos.

The basic price covers three hours and a member of staff ___(136)___ the equipment. ___(137)___. Popcorn and soft drinks can be added for $6 per person.

Weekend dates fill up quickly, so we recommend booking at least a month ahead. If you stop by on a weekday morning, one of our managers ___(138)___ you around.""")], [
 ("vocabCollocation","","seats",["sits","fills","settles"],"Seat làm ngoại động từ: có đủ chỗ ngồi cho. Sit không đi với tân ngữ chỉ số khách."),
 ("grammarWordForm","","to operate",["operates","operated","operate"],"Covers đã là động từ chính. A member of staff to operate: một nhân viên để vận hành máy."),
 ("textInsertSentence","","You are welcome to bring your own cake as well",["The theater was closed for repairs last winter","Tickets for tonight's film are sold at the door","Our armchairs can be delivered to your home"],"Câu sau nói về bỏng ngô và nước uống mua thêm, nên câu chèn cùng chủ đề đồ ăn trong tiệc."),
 ("grammarTense","","will gladly show",["would have gladly shown","gladly showed","is gladly shown"],"If you stop by là điều kiện loại một, vế chính dùng will. Quản lý là người dẫn đi xem nên dùng chủ động."),
]),
("p6c", [("instructions", "Caring for Your Oak Table", """Thank you for choosing a Brandvold oak table. ___(139)___ proper care, it will remain in your family for generations.

Wipe the surface with a soft, damp cloth and dry it immediately. ___(140)___ cleaning products that contain alcohol, as these can remove the protective finish. Always place a mat under hot dishes.

Because oak is a natural material, it reacts to changes in the air. In a heated room, small gaps may appear between the boards. ___(141)___. They usually close again in the spring.

We suggest oiling the table once a year. Apply a thin layer, wait for ten minutes, and wipe away ___(142)___ has not been absorbed.""")], [
 ("grammarPreposition","","With",["By","Despite","Toward"],"With proper care: nếu được chăm sóc đúng cách. By cần V-ing, ví dụ by caring."),
 ("vocabCollocation","","Avoid",["Refuse","Prevent","Deny"],"Avoid + danh từ: tránh dùng. Refuse là từ chối điều được mời, prevent là ngăn một sự việc xảy ra."),
 ("textInsertSentence","","This is normal and should not worry you",["The gaps must be filled by a professional at once","Oak is also used to make floors and doors","The table was delivered in several boxes"],"This là việc xuất hiện khe hở, they ở câu sau là các khe đó. Khe tự khép lại nên không cần thợ trám."),
 ("grammarPronoun","","whatever",["which","that","anything"],"Whatever vừa là tân ngữ của wipe away vừa là chủ ngữ của has not been absorbed. Anything thì phải có thêm that."),
]),
("p6d", [("e-mail", "Your journey on January 15", """To: Adaeze Obi
From: Summit Rail Customer Relations
Date: January 22
Subject: Your journey on January 15

Dear Ms. Obi,

We were sorry to hear about your journey from Carrick to Dunmore. Our records show that the train left on time but was held outside Dunmore for seventy minutes ___(143)___ a signal failure.

Passengers who are delayed by more than an hour are ___(144)___ to a refund of half the fare. We have sent $31 to the card that you used for your booking. ___(145)___.

You also mentioned that no announcements were made on board. This should not have happened, and we ___(146)___ the matter with the crew. Thank you for bringing it to our attention.

Sincerely,
Edmund Rask""")], [
 ("grammarConjunction","","because of",["because","in case of","in addition to"],"A signal failure là cụm danh từ, nên loại because. In case of nghĩa là phòng khi, chỉ việc chưa xảy ra."),
 ("vocabCollocation","","entitled",["allowed","deserved","authorized"],"Be entitled to + danh từ: có quyền được hưởng. Allowed và authorized đi với to + động từ."),
 ("textInsertSentence","","It should appear in your account within five days",["Please tell us which card you would like to use","Your train is expected to depart at 9:15","Unfortunately, no refund can be given for delays"],"It là khoản 31 đô vừa chuyển. Tiền đã gửi vào thẻ dùng lúc đặt vé nên không cần hỏi thẻ nào."),
 ("grammarTense","","have raised",["were raised","will have been raised","raising"],"Có tân ngữ the matter nên cần chủ động, và việc đã làm xong tính đến lúc viết thư. Raise a matter with: nêu vấn đề với ai."),
]),
]

SINGLE = [
("p7a", [("text message chain", None, """Hye-jin Seo (10:20 A.M.)
I've reached the Ridley farm to photograph the goats for the cheese label. There's nobody here.

Patrick Dunne (10:22 A.M.)
Mr. Ridley said he'd meet you at the gate at ten. Have you called him?

Hye-jin Seo (10:23 A.M.)
Twice. No answer. The goats are in the field, though, and the light is perfect.

Patrick Dunne (10:25 A.M.)
We only need the animals, not him.

Hye-jin Seo (10:26 A.M.)
The gate's closed, and I don't like to go in without asking.

Patrick Dunne (10:28 A.M.)
Quite right. Hold on. I have his daughter's number somewhere.

Hye-jin Seo (10:33 A.M.)
Never mind. A tractor's coming up the road, and the driver's waving.

Patrick Dunne (10:34 A.M.)
Good. Get one with the barn behind them if you can.""")], [
 ("readScanning","Why is Ms. Seo at the farm?","To take some pictures",["To buy some cheese","To repair a gate","To interview a farmer"],"To photograph the goats for the cheese label. Phô mai chỉ là sản phẩm cần nhãn."),
 ("readInference","At 10:33 A.M., what does Ms. Seo most likely mean when she writes, \"Never mind\"?","She does not need a telephone number.",["She has decided to leave the farm.","She is not worried about the closed gate.","She has already taken enough photographs."],"Ông Dunne đang tìm số con gái chủ trại, nhưng có người lái máy kéo tới vẫy tay, có vẻ là ông Ridley, nên không cần nữa."),
]),
("p7b", [("advertisement", "The Paper Lantern Bookshop: A Book a Month", """Tell us three books that you loved and one that you could not finish. Every month, one of our booksellers will choose a paperback for you and mail it with a handwritten note.

Already read it? Send it back within two weeks, and we will find you another.

Six months: $96
Twelve months: $180
Delivery within the country is included. For addresses abroad, add $5 per parcel.

Is it a gift? We will write to the lucky reader and ask the questions ourselves. Orders received by December 10 will begin before the holidays.""")], [
 ("readScanning","What are new customers asked to do?","Describe their reading preferences",["Choose books from a monthly list","Write a short review of a novel","Visit the shop in person"],"Kể ba cuốn mình thích và một cuốn đọc không nổi. Người chọn sách là nhân viên hiệu sách."),
 ("readScanning","What is indicated about the service?","Customers can exchange a book they know.",["Shipping is free for addresses in any country.","Only new hardcover books are sent.","Gift orders are accepted only in December."],"Already read it? Send it back ... we will find you another. Sách gửi đi là bìa mềm (paperback), và gửi ra nước ngoài mất thêm 5 đô."),
]),
("p7c", [("notice", "Filming on Weaver Street", """On Monday, May 19, and Tuesday, May 20, scenes for the television series The Clockmaker will be filmed on Weaver Street between Pine Avenue and the canal. The series is set in 1890, so any cars parked on this block must be moved by 5:00 A.M. on Monday. Free parking will be provided in the garage on Pine Avenue for residents who show this notice.

Shops will remain open. Pedestrians may be asked to wait for a few minutes while the cameras are running. Shop owners whose signs have to be covered will receive $150 for each day of filming.

Would you like to be seen in the background? Come to the tent on the corner at 6:00 A.M. on either day. Costumes will be supplied. Long beards are especially welcome.""")], [
 ("readInference","Why most likely must cars be moved?","They would look out of place in a scene.",["They could be damaged by heavy equipment.","The surface of the road is being repaired.","The garage on Pine Avenue needs customers."],"The series is set in 1890, so ...: năm 1890 trên phố chưa có xe hơi như bây giờ."),
 ("readScanning","What will some shop owners receive?","A daily payment",["A part in a series","Free advertising","A parking permit"],"$150 for each day of filming, dành cho chủ tiệm phải che biển hiệu."),
]),
("p7d", [("e-mail", "Invoice 318", """To: Kofi Mensah
From: Laura Stenberg, Stenberg Ceramics
Date: June 4
Subject: Invoice 318

Dear Mr. Mensah,

On June 2, we received $1,480 from your restaurant for invoice 318. Thank you, but that invoice had already been paid in full on May 20. I suspect that the reminder we mailed on May 19 crossed with your payment.

I can return the money to you this week. Alternatively, since you mentioned that you would be needing more soup bowls for the terrace, I could put it toward those. Bowls of the same design are in stock and could be sent within three days. Just tell me which you would prefer.

I apologize for the confusion.

Laura Stenberg""")], [
 ("readPurpose","Why was the e-mail sent?","To report that a bill was paid twice",["To remind a customer about an unpaid bill","To announce a new design for some bowls","To apologize for the late delivery of an order"],"Tiền đến ngày 2/6 cho hoá đơn đã trả đủ từ 20/5. Reminder là thư nhắc nợ cũ, nguyên nhân của sự nhầm lẫn."),
 ("readScanning","What does Ms. Stenberg offer to do?","Apply a payment to a future purchase",["Lower the price of some soup bowls","Replace some items that were damaged in transit","Deliver an order without charging for it"],"Put it toward those: dùng số tiền thừa để trả cho đợt bát sắp mua."),
]),
("p7e", [("Web page", "Norvane Air: Traveling with Musical Instruments", """Small instruments. Violins, flutes, and other instruments in a case no longer than 90 centimeters may be taken into the cabin in place of your usual carry-on bag. Since space above the seats is limited, we suggest that you purchase priority boarding, which costs $9.

Larger instruments. A guitar or cello may travel on the seat beside you. You will need to buy a ticket for it at the adult fare, but taxes are not charged for instruments. Please book by telephone, because our Web site cannot process these tickets. The instrument must be placed next to the window.

Instruments in the hold. Cases that weigh up to 23 kilograms are accepted as ordinary checked baggage. They must be hard. We cannot accept responsibility for instruments in soft cases.

Rare materials. Some older instruments contain ivory or protected types of wood, and you may need a certificate to take them across a border. Contact the customs authorities of both countries well before you travel.""")], [
 ("readInference","What is suggested about passengers who take a violin into the cabin?","They may not bring another carry-on bag.",["They must pay the adult fare twice.","They have to sit next to a window.","They are given priority boarding for free."],"In place of your usual carry-on bag: thay cho hành lý xách tay, không phải thêm vào. Lên máy bay trước thì tốn 9 đô."),
 ("readScanning","How can a passenger reserve a seat for a cello?","By calling the airline",["By using a Web site","By paying at the gate","By writing to a travel agent"],"Please book by telephone, vì trang web không xử lý được loại vé này."),
 ("readScanning","According to the Web page, why might a passenger contact customs authorities?","To find out whether a document is needed",["To declare the price of a new instrument","To report that an instrument was damaged on a flight","To request a refund of some taxes"],"You may need a certificate khi nhạc cụ có ngà voi hoặc gỗ quý."),
]),
("p7f", [("article", "Umbrellas on Loan", """OSTERLY (November 5)—Few objects are lost as often as the umbrella, and few companies have tried to make money from that fact. Shelter, founded by sisters Anneke and Lotte Visser, rents out umbrellas from orange stands in 140 shops and metro stations. A customer unlocks one with a phone, pays 80 cents for the day, and returns it to any stand.

The idea came to the sisters in a café, when Lotte counted eleven umbrellas that customers had left behind that week. "The owner begged us to take them," Anneke recalls. They did, and those eleven became the company's first stock.

What surprised investors was that people bring the umbrellas back. Just 4 percent disappear each year. Anneke gives some of the credit to the fee for keeping one, which is a steep $30, and the rest to the design. "They are bright orange and rather ugly," she says. "Nobody wants to be caught with one on a sunny day."

Rain, of course, cannot be scheduled. To bring in money during the dry months, the company sells advertising space on its stands, and next summer it will test a line of sunshades at Osterly Beach.""")], [
 ("readScanning","How did the sisters obtain their first umbrellas?","They took lost ones from a café.",["They bought them from a shop.","They designed them with an investor.","They found them in metro stations."],"Mười một chiếc khách bỏ quên ở quán, chủ quán nài họ lấy đi. Ga tàu là nơi đặt quầy cho thuê."),
 ("readVocabInContext","In the article, the word \"steep\" in paragraph 3 is closest in meaning to","high",["sudden","sloping","difficult"],"A steep $30, so với giá thuê 80 cent: đắt. Sloping là nghĩa đen, tả con dốc."),
 ("readInference","What is suggested about the company?","Its rental income depends on the weather.",["Its umbrellas are admired for their design.","It loses a large share of its umbrellas each year.","It will move its stands to a beach."],"Rain cannot be scheduled, nên mùa khô phải bán quảng cáo và thử cho thuê ô che nắng. Tỷ lệ mất chỉ 4 phần trăm."),
]),
("p7g", [("letter", None, """Dear Ms. Rowntree,

Three years ago, you agreed to sponsor an apprentice at the Selkirk School of Watchmaking. — [1] —. I am pleased to report that Daniel Osei completed his training last week with the highest marks in his class.

For his final project, Daniel restored a pocket watch that had not worked since 1931. — [2] —. He had to make four of them by hand, as the original manufacturer closed long ago. The watch is now on display in our entrance hall, and it has lost only six seconds in a month. — [3] —.

Daniel has accepted a position with a repair shop in Edinburgh and will start there in September. Before he leaves, he would very much like to thank you in person. — [4] —. Would you be free to join us for lunch at the school on any Friday in July? Naturally, we would pay for your train ticket.

We also hope that you will consider supporting another student. A form is enclosed, but there is no need to decide before the end of the year.

Yours sincerely,
Agnes Muir, Principal""")], [
 ("readPurpose","What is one purpose of the letter?","To share news of a student's success",["To offer Ms. Rowntree a teaching position","To request the return of a valuable watch","To announce the closing of a school"],"Daniel tốt nghiệp với điểm cao nhất lớp. Closed là chuyện của nhà sản xuất đồng hồ ngày xưa."),
 ("readScanning","What is Ms. Rowntree invited to do?","Attend a meal",["Judge a contest","Tour a repair shop","Give a speech"],"Join us for lunch at the school on any Friday in July."),
 slot(2,"When he opened it, he discovered that several of its parts were missing.","It là chiếc đồng hồ vừa nhắc, và câu sau He had to make four of them cần một danh từ số nhiều đứng trước: parts."),
]),
("p7h", [("online chat discussion", None, """Salma Rahimi (2:10 P.M.)
Hi, both. The city has approved our street festival for September 12, but with one condition. We need a first-aid station with a qualified nurse, and we have to name the person by Friday.

Dylan Cho (2:12 P.M.)
Didn't the Red Lion Clinic send someone last year?

Salma Rahimi (2:13 P.M.)
They did. I've just called them. The nurse who came has moved away, and they're short of staff themselves.

Paula Nunez (2:15 P.M.)
My brother-in-law's a nurse at Mercy Hospital. He'd probably love to help. He plays in one of the bands, though, so he'll be on stage from three to four.

Dylan Cho (2:19 P.M.)
The rule says that the station has to be staffed at all times.

Salma Rahimi (2:20 P.M.)
It's only an hour. Could anyone cover for him?

Paula Nunez (2:22 P.M.)
I'll ask whether a colleague could come with him. We could offer them both dinner from the food stands.

Dylan Cho (2:23 P.M.)
And we could pay them from what's left of the safety budget. There's about $400.

Salma Rahimi (2:24 P.M.)
Perfect. Paula, let me know by Thursday evening. I'll leave the name blank on the form until then.

Paula Nunez (2:25 P.M.)
Will do.""")], [
 ("readScanning","What must the organizers do by Friday?","Identify a medical worker",["Change the date of a festival","Pay a fee to the city","Submit a list of food stands"],"We have to name the person by Friday, the person là y tá có bằng."),
 ("readInference","What is suggested about the Red Lion Clinic?","It has helped with the event before.",["It has recently hired another nurse.","It will close on the day of the festival.","It is run by a relative of Ms. Nunez."],"Năm ngoái phòng khám có cử người. Người thân của cô Nunez làm ở bệnh viện Mercy."),
 ("readInference","At 2:19 P.M., what does Mr. Cho imply when he writes, \"The rule says that the station has to be staffed at all times\"?","One nurse would not be enough.",["The festival should end earlier.","The clinic should be contacted again.","The band should not be allowed to play."],"Người y tá bận diễn từ ba đến bốn giờ, nên trạm sẽ trống một tiếng. Vì vậy cả nhóm đi tìm người thứ hai."),
 ("readScanning","What does Ms. Rahimi say about a form?","It will not be completed yet.",["It was rejected by the city.","It must be signed by a doctor.","It was sent to the wrong office."],"I'll leave the name blank on the form until then."),
]),
("p7i", [("article", "Old Grain, New Customers", """Marit Solberg was clearing out her grandfather's barn when she found a tin box with a label in his handwriting: Winter wheat, 1948. — [1] —. Most seeds lose the ability to grow after a decade or so. Out of curiosity, she planted two hundred of them anyway. Eleven came up.

Fourteen years later, descendants of those eleven plants cover 300 hectares on nine farms. The variety, which Solberg named Tin Box, yields about a third less grain than modern wheat, and for a long time that figure ended every conversation. "Farmers would look at the number and wish me a nice day," she says. — [2] —.

Two dry summers changed their minds. While modern wheat withered, Tin Box, whose roots reach nearly twice as deep, lost almost nothing. — [3] —. Bakers took an interest too, because the flour has a nutty taste and because customers like a story. Solberg now sells it for double the price of ordinary flour.

Success has brought its own worries. A large food company has offered to buy the rights to the variety, and some of her partners are tempted. Solberg is not. She has instead deposited seeds with three public collections, where any farmer may request them. — [4] —. "My grandfather did not put a price on the box," she says. "He put a date on it.\"""")], [
 ("readPurpose","What is the article mainly about?","The return of an old type of wheat",["The effects of dry weather on bakeries","A disagreement between two food companies","A new method of storing seeds"],"Giống lúa mì năm 1948 được trồng lại và bán được. Khô hạn và lời mua của công ty chỉ là các chặng trong câu chuyện."),
 ("readVocabInContext","In the article, the word \"yields\" in paragraph 2 is closest in meaning to","produces",["surrenders","permits","delays"],"Yields less grain: cho sản lượng ít hơn. Surrender là nghĩa nhượng bộ của yield."),
 ("readScanning","What advantage does Tin Box have over modern wheat?","It copes better with a lack of rain.",["It can be harvested twice a year.","It produces more grain per hectare.","It is cheaper for bakers to buy."],"Hai mùa hè khô hạn mà gần như không mất mùa, nhờ rễ sâu gấp đôi. Sản lượng thì kém một phần ba, giá bột lại gấp đôi."),
 slot(1,"She had little hope of growing anything from it.","It là hộp hạt giống vừa tìm thấy. Câu sau giải thích vì sao ít hy vọng (hạt để lâu mất khả năng nảy mầm), rồi anyway: vẫn cứ trồng."),
]),
("p7j", [("e-mail", "Why the boots come back", """To: Valentina Russo, Director of Online Sales
From: Henrik Aalto
Date: October 3
Subject: Why the boots come back

Dear Valentina,

You asked me to find out why 31 percent of the hiking boots that we sell online are returned, when the figure for our other shoes is 12 percent. I have now read the comments on 600 return forms and tried on the boots myself.

I expected to find a fault in the boots. There is none. Nearly seven out of ten customers wrote that they were too small, and the reason is simple. Our size chart was made for ordinary shoes, which people wear with thin socks. Hikers wear thick ones, and they need about half a size more. Our shop assistants know this and bring out a larger pair without being asked. A Web site cannot do that unless we tell it to.

I also noticed something in the dates. Returns are highest in the two weeks after a sale. Some customers seem to order two sizes when the price is low, keep one pair, and send back the other. This costs us about $9 per parcel, but those customers do buy something in the end, so I would not discourage them.

My suggestion is to add one line to the page: "Wearing thick socks? Choose half a size larger." It would cost nothing, and we could do it tomorrow. If the rate has not fallen below 20 percent by the end of December, I would propose a separate size chart for boots, which the design team tells me would take about six weeks.

I will be at the Lindholm store on Thursday, filming our assistants as they measure customers' feet. A short video might help as well. Let me know if you would like to come along.

Henrik""")], [
 ("readPurpose","Why did Mr. Aalto write the e-mail?","To present the results of an investigation",["To complain about the quality of some boots","To request additional staff for a store","To announce a sale of hiking equipment"],"Bà Russo nhờ tìm nguyên nhân, ông đọc 600 phiếu trả hàng rồi báo lại. Chất lượng giày thì không có lỗi."),
 ("readScanning","What is the main reason that the boots are returned?","Customers order the wrong size.",["The soles wear out too quickly.","The pictures online are misleading.","Thick socks are not included."],"Nearly seven out of ten wrote that they were too small, vì bảng cỡ làm cho giày thường. Tất dày là lý do cần cỡ lớn hơn."),
 ("readInference","What does Mr. Aalto suggest about customers who order two sizes?","They should not be stopped from doing so.",["They should pay to return their parcels.","They rarely keep either pair of boots.","They should be offered a lower price."],"Those customers do buy something in the end, so I would not discourage them."),
 ("readScanning","What might happen if returns do not fall by the end of December?","A new chart will be created.",["A video will be removed.","The boots will no longer be sold online.","The Lindholm store will be closed."],"I would propose a separate size chart for boots."),
]),
]

MULTI = [
("p7k", [("advertisement", "Apartments for Rent: Quayside Court", """Quayside Court is a renovated warehouse just five minutes on foot from Tollgate Station. Every apartment has a balcony and a fitted kitchen.

Unit 3: one bedroom, first floor, $1,150 per month
Unit 8: two bedrooms, second floor, $1,480 per month
Unit 11: two bedrooms, third floor, river view, $1,690 per month
Unit 14: three bedrooms, fourth floor, river view, $2,100 per month

Heating is included in the rent, but electricity is not. Parking spaces can be rented for $90 per month. Cats and other small pets are welcome. Dogs are not allowed above the first floor. The minimum lease is twelve months.

To arrange a viewing, write to Samir Khoury at rentals@quayside.example."""),
("e-mail", "Two-bedroom apartment", """To: rentals@quayside.example
From: Bettina Kraus
Date: February 17
Subject: Two-bedroom apartment

Dear Mr. Khoury,

My employer is moving me to your city, and I will start work there on April 1. A colleague who lives at Quayside Court suggested that I write to you. She tells me that she has never heard a sound from her neighbors and that repairs are made within a day.

I need two bedrooms, because I work from home twice a week and use one as an office. I would be willing to pay a little more for a view of the river. I have a cat, who is fourteen and spends her days asleep. I do not own a car and have no plans to buy one.

My one concern is the length of the lease. My contract is for nine months, although it will very likely be extended. Would you consider a shorter period?

I will be in the city on February 26 and 27 and could come to see the apartment on either day.

Bettina Kraus""")], [
 ("readScanning","What is true about all of the apartments?","The rent covers the cost of heating.",["They look out over a river.","They come with a parking space.","They are in a newly constructed building."],"Heating is included in the rent. Toà nhà là nhà kho cải tạo (renovated), không phải xây mới."),
 ("readCrossReference","Which apartment would most likely suit Ms. Kraus?","Unit 11",["Unit 3","Unit 8","Unit 14"],"Cần hai phòng ngủ nên còn Unit 8 và Unit 11. Cô chịu trả thêm để có cảnh sông: Unit 11.",2),
 ("readCrossReference","What condition in the advertisement could be a problem for Ms. Kraus?","The minimum rental period",["The rule about animals","The price of parking","The date of the viewing"],"Hợp đồng thuê tối thiểu mười hai tháng, còn hợp đồng làm việc của cô chỉ chín tháng. Mèo thì được nuôi."),
 ("readInference","What is suggested about Ms. Kraus's colleague?","She is satisfied with her apartment.",["She will share an apartment with Ms. Kraus.","She is planning to move out in April.","She works for Mr. Khoury."],"Hàng xóm yên tĩnh, hỏng gì sửa trong ngày, và còn giới thiệu cho người khác."),
 ("readScanning","How does Ms. Kraus plan to use one of the bedrooms?","As a place to work",["As a room for guests","As storage space","As a room for her cat"],"I work from home twice a week and use one as an office."),
]),
("p7l", [("article", "Lindmoor to Dim Its Lights", """LINDMOOR (March 3)—From April 1, most street lamps in Lindmoor will be switched off between midnight and 5:00 A.M. The town council approved the plan last night by seven votes to four. It is expected to save $85,000 a year, which will be spent on repairing roads.

Lamps will stay on around the hospital, outside the railway station, and at all pedestrian crossings. "We are not plunging anyone into darkness," said council member Ruben Castell, who proposed the plan. The neighboring town of Fairhaven made the same change two years ago, he noted, and the number of accidents there has not risen.

Opponents had asked for lamps that grow brighter when someone walks by. The council judged that these would cost too much to install. The plan will be reviewed in October, and residents may send their comments to the town hall until September 15."""),
("letter", None, """To the Editor:

I read your article "Lindmoor to Dim Its Lights" (March 3) with interest, because I am a baker, and I walk to my shop on Orchard Lane at three every morning.

I do not object to saving money. I do object to the comparison with Fairhaven, a quiet place with hardly anyone on the streets after ten. Lindmoor has two factories that run all night, and some three hundred of us walk to or from work in the small hours. Nobody on the council seems to have asked us what we think.

Last week, I wrote to Mr. Castell and invited him to walk with me on the first of April. To his credit, he has accepted. We will meet outside the railway station at three, and anyone who would like to join us is welcome. Bring a flashlight. You will not need it until we leave the station.

Iris Kettering""")], [
 ("readScanning","How will the money that is saved be used?","To improve some roads",["To expand a hospital","To install brighter lamps","To lower local taxes"],"Will be spent on repairing roads. Đèn tự sáng thì hội đồng đã bác vì quá đắt."),
 ("readVocabInContext","In the article, the word \"judged\" in paragraph 3 is closest in meaning to","concluded",["criticized","competed","sentenced"],"Judged that ...: nhận định, đi đến kết luận rằng. Sentenced là nghĩa xét xử ở toà."),
 ("readPurpose","Why did Ms. Kettering write the letter?","To point out a weakness in an argument",["To support a proposal made by a council member","To thank the council for a decision","To report an accident near a factory"],"I do object to the comparison with Fairhaven: hai thị trấn khác nhau nên lập luận của ông Castell không vững."),
 ("readCrossReference","What is suggested about the place where the walk will begin?","Its lights will stay on at night.",["It is next to Ms. Kettering's bakery.","It is closed until five in the morning.","It was recently renovated."],"Gặp trước nhà ga, mà bài báo nói đèn ngoài ga vẫn bật. Vì vậy rời ga mới cần đèn pin."),
 ("readCrossReference","What is indicated about the person who accepted Ms. Kettering's invitation?","He came up with the plan.",["He voted against the plan.","He works at a factory at night.","He used to live in Fairhaven."],"Người nhận lời là ông Castell, và bài báo ghi who proposed the plan."),
]),
("p7m", [("Web page", "Quill & Press: Business Cards", """Choose your paper (price per 100 cards)
Classic: smooth, white, $24
Linen: lightly textured, $32
Cotton: extra thick, $45

Rounded corners cost an additional $5 per 100 cards.

Printing takes four business days. With our rush service, cards are ready in one business day for an extra $20 per order.

Orders of 500 cards or more are delivered free of charge. For smaller orders, delivery is $8.

Before we print anything, we will send you a digital proof, and we begin as soon as you approve it. If you find a mistake after that, we can reprint the cards at the regular price."""),
("order form", "Quill & Press: Order 6092", """Date: Monday, April 14
Customer: Oriol Vidal, Vidal Acoustics
Quantity: 600 (Oriol Vidal, 300; Janet Brook, 300)
Paper: Linen
Corners: Rounded
Service: Standard
Proof sent: April 14
Proof approved by: O. Vidal, April 15"""),
("e-mail", "Order 6092", """To: Quill & Press
From: Oriol Vidal
Date: Tuesday, April 22
Subject: Order 6092

Hello,

The cards for Order 6092 arrived yesterday, and the paper is even nicer than I had imagined. Unfortunately, there is a mistake on the ones for my colleague. Her e-mail address has one letter missing. I have looked at the proof again, and I must admit that the mistake is there as well. I checked my own card carefully and hers hardly at all.

I would therefore like to order 300 more for Ms. Brook, on the same paper. The correct address is attached. She leaves for a trade fair in Milan on Friday morning, so I need them by Thursday, which means that the standard service will not do.

One more thing. The rounded corners look fine on mine, but Ms. Brook would rather have square ones this time.

Oriol Vidal""")], [
 ("readScanning","According to the Web page, what is true about every order?","Customers see a design before it is printed.",["It is delivered within four days.","Delivery is included in the price.","It is printed on recycled paper that is extra thick."],"Before we print anything, we will send you a digital proof. Miễn phí giao hàng chỉ từ 500 thẻ."),
 ("readCrossReference","What is indicated about the delivery of Order 6092?","It was free.",["It was late.","It cost $8.","It was sent in two parts."],"Đơn 600 thẻ, vượt mức 500 nên không mất phí giao hàng."),
 ("readCrossReference","What will Mr. Vidal most likely have to do?","Pay for the replacement cards",["Return the original cards","Approve the first proof again","Collect the new cards in person"],"Lỗi có sẵn trong bản mẫu ông đã duyệt ngày 15/4, mà trang web nói lỗi phát hiện sau khi duyệt thì in lại theo giá thường."),
 ("readCrossReference","How much will Mr. Vidal most likely be charged for faster printing?","$20",["$5","$8","$32"],"Dịch vụ thường mất bốn ngày làm việc, không kịp thứ Năm, nên phải dùng rush service: thêm 20 đô.",2),
 ("readScanning","How will the new cards be different from the first ones?","Their corners will be square.",["They will have a smoother surface.","They will be printed on thicker paper.","They will not show an e-mail address."],"Ms. Brook would rather have square ones this time. Giấy vẫn như cũ."),
]),
("p7n", [("memo", "New carpets", """To: All Staff
From: Gareth Pugh, Office Services
Date: July 1

New carpets will be laid on every floor during July. Each floor will be closed for two working days. Please pack your personal items into the boxes provided by the evening before.

Floor 1 (Sales): July 8–9
Floor 2 (Design): July 10–11
Floor 3 (Finance): July 15–16
Floor 4 (Legal): July 17–18

While your floor is closed, you may work from home or use a desk in the training center across the street. The training center has only 30 places, which must be reserved with my assistant, Nadia Rehman.

Computers will be moved by the contractor. Please do not carry them yourself."""),
("e-mail", "Carpets on our floor", """To: Gareth Pugh
From: Sunniva Dahl
Date: July 2
Subject: Carpets on our floor

Dear Gareth,

The dates for our floor could hardly be worse. The half-year accounts are due on July 17, and eleven of us will be working late all that week. We also need the large printers, and there are none in the training center.

Would it be possible for us to trade with another department? I have spoken with Arturo Bassi in Design, who says that his team could easily go later.

Sunniva"""),
("e-mail", "Change to the carpet schedule", """To: All Staff
From: Gareth Pugh
Date: July 4
Subject: Change to the carpet schedule

Dear colleagues,

Finance and Design have agreed to trade dates. All other dates remain the same. My thanks to both teams.

New carpets give off a strong smell for a day or two, so the windows will be left open on the first night. Please clear all papers from your desks before you leave, or you may find them in the street.

Finally, Nadia will be on vacation from July 7 until the end of the month. While she is away, Felix Amadi will take over her duties.

Gareth""")], [
 ("readScanning","According to the memo, what should employees not do?","Move their own computers",["Work from home","Pack their belongings","Use the training center"],"Computers will be moved by the contractor. Please do not carry them yourself."),
 ("readCrossReference","On what floor does Ms. Dahl most likely work?","Floor 3",["Floor 1","Floor 2","Floor 4"],"Lịch trùng tuần chốt sổ ngày 17/7 và cô lo báo cáo tài chính nửa năm: phòng Finance, tầng 3. Design là phòng cô xin đổi.",2),
 ("readCrossReference","When will new carpets be laid in the Design department?","On July 15–16",["On July 8–9","On July 10–11","On July 17–18"],"Lịch cũ của Design là 10–11/7. Đổi cho Finance nên thành 15–16/7.",2),
 ("readInference","Why are employees asked to clear their desks?","Wind could carry their papers away.",["Dust could damage their documents.","Cleaners will be working at night.","Other employees will use the desks."],"Cửa sổ mở suốt đêm, or you may find them in the street: giấy tờ có thể bay ra đường."),
 ("readCrossReference","What should an employee who wants a desk in the training center on July 17 do?","Contact Mr. Amadi",["Write to Ms. Rehman","Speak with Mr. Bassi","Ask Ms. Dahl for a place"],"Chỗ ngồi phải đặt qua Nadia Rehman, nhưng cô nghỉ từ 7/7 và Felix Amadi làm thay."),
]),
("p7o", [("announcement", "Design a Bench for Wharf Park", """The city of Norholt invites designers to create a wooden or recycled bench for Wharf Park.

Rules
Each designer or team may submit one design.
The bench must seat at least three people.
Building one bench may not cost more than $1,200.
Entries are due by May 31.

Prizes
First prize: $5,000, and twenty benches will be installed in the park
Second prize: $2,000
Public's choice: $1,000, decided by an online vote in June

The first two prizes are awarded by a jury. Results will be announced on July 10."""),
("e-mail", "Two questions about the contest", """To: Norholt Parks Department
From: Cosima Reiter
Date: May 12
Subject: Two questions about the contest

Hello,

I am preparing an entry together with a fellow student, and I have two questions.

Our bench is made from old fishing nets that are melted and pressed into boards. The harbor authority gives us the nets for nothing, but the pressing is costly, and our first bench came to $1,350. If twenty were made at once, we believe that the cost would fall to about $900 each. Which figure counts?

Second, we have drawn the bench with a small table in the middle, so that people can play chess. This leaves room for two people, one at each end. Would that be a problem?

Cosima Reiter"""),
("article", "Bench Made of Nets Wins Over the Public", """NORHOLT (July 11)—Catch, a bench made of old fishing nets, received more than half of the 4,100 votes that were cast online in the city's design contest. The jury saw things differently. It gave first prize to an oak bench by the architect Piet Vos and second prize to a folding bench from the studio Halvorsen.

Catch seats four. Its designers, Cosima Reiter and Jonah Adeleke, are both in their final year at Norholt College of Art. An early version, Reiter said, had included a chess table. "We took it out after a helpful e-mail from the parks department," she said. "Then we made the bench longer, just to be safe."

The pair may yet see their work by the water. The harbor authority, which supplied the nets, has asked them what ten benches would cost.""")], [
 ("readScanning","What is indicated about the contest?","Each participant may enter only once.",["It is open only to students of design.","All of the prizes are decided by a vote.","Entries must be built out of wood."],"Each designer or team may submit one design. Vật liệu tái chế cũng được, và chỉ một giải do bỏ phiếu."),
 ("readCrossReference","Why did Ms. Reiter ask about the cost?","Her first bench was over the limit.",["She had to pay for some old nets.","She could not afford the entry fee.","She thought the prizes were too small."],"Chiếc đầu tốn 1.350 đô, còn thể lệ giới hạn 1.200 đô. Lưới thì được cho không."),
 ("readCrossReference","What did the parks department most likely tell Ms. Reiter?","Her design did not have enough seats.",["Her material was not acceptable.","Her entry had arrived after the deadline.","Her bench was too long for the park."],"Thể lệ yêu cầu ít nhất ba chỗ, bản vẽ đầu chỉ có hai. Sau e-mail trả lời, họ bỏ bàn cờ và làm ghế dài ra."),
 ("readCrossReference","How much prize money did Ms. Reiter and Mr. Adeleke most likely receive?","$1,000",["$2,000","$3,000","$5,000"],"Họ thắng phần bỏ phiếu trực tuyến, tức giải Public's choice: 1.000 đô. Hai giải của ban giám khảo về tay người khác.",0),
 ("readInference","What does the article suggest about Catch?","It might be placed near the harbor.",["It will replace an oak bench in the park.","It will be sold by the studio Halvorsen.","It was designed by a team of architects."],"May yet see their work by the water, và cảng vụ đã hỏi giá mười chiếc."),
]),
]
