"""Test 5, Reading: the words only. make_reading_packs.py builds the packs."""

SLOTS = ["[1]", "[2]", "[3]", "[4]"]
def slot(n, sentence, why):
    prompt = ("In which of the positions marked [1], [2], [3], and [4] does the "
              f"following sentence best belong?\n\"{sentence}\"")
    return ("readSentencePlacement", prompt, SLOTS[n-1], [s for i, s in enumerate(SLOTS) if i != n-1], why, n-1)


PART5 = [
 ("vocabCollocation","The mayor will ------- over the opening ceremony of the new concert hall.","preside",["persist","provide","precede"],"Preside over: chủ trì. Precede là đi trước, không cần giới từ."),
 ("grammarConjunction","------- the museum is popular with tourists, local residents rarely visit it.","While",["Despite","Because of","So that"],"While ở đây nghĩa là tuy, đối chiếu hai vế. Despite và Because of không đi với mệnh đề."),
 ("grammarWordForm","The factory has become ------- dependent on imported parts.","increasingly",["increasing","increased","increase"],"Bổ nghĩa cho tính từ dependent nên cần trạng từ."),
 ("vocabCollocation","The software allows managers to ------- the progress of several projects at once.","monitor",["remark","witness","overhear"],"Monitor progress: theo dõi tiến độ. Witness là tận mắt chứng kiến một sự việc."),
 ("grammarTense","By next June, Ms. Olsen ------- the branch for ten years.","will have managed",["has managed","manages","had managed"],"By + mốc tương lai kèm for ten years: tương lai hoàn thành."),
 ("grammarPreposition","The new policy was introduced ------- response to complaints from customers.","in",["on","by","with"],"Cụm cố định: in response to."),
 ("vocabCollocation","The guest speaker was unable to attend owing to ------- circumstances.","unforeseen",["uninformed","unfinished","unspoken"],"Unforeseen circumstances: việc ngoài dự tính. Uninformed tả người thiếu thông tin."),
 ("grammarPronoun","The prize will be given to ------- submits the best design.","whoever",["whomever","anyone","who"],"Từ cần điền là chủ ngữ của submits nên dùng whoever, dù đứng sau to. Anyone thì phải có thêm who."),
 ("grammarWordForm","The ------- between the two airlines came to an end last year.","partnership",["partner","partnered","partnering"],"Cần danh từ chỉ quan hệ hợp tác. Partner là người hoặc công ty đối tác, không đi với between."),
 ("vocabCollocation","The bank has decided to ------- its fees for customers under the age of eighteen.","waive",["wave","resign","forgive"],"Waive a fee: miễn phí. Wave là vẫy tay, đồng âm. Forgive đi với người hoặc khoản nợ."),
 ("grammarTense","While the elevator -------, visitors should use the stairs beside the café.","is being repaired",["is repairing","has repaired","repairs"],"Thang máy đang được sửa: bị động tiếp diễn."),
 ("grammarConjunction","Your order will be shipped ------- payment has been received.","once",["during","despite","soon"],"Once + mệnh đề: ngay khi. Soon là trạng từ, phải là as soon as mới nối được mệnh đề."),
 ("vocabCollocation","The bridge was designed to ------- strong winds and heavy traffic.","withstand",["withhold","withdraw","understand"],"Withstand: chịu được. Withhold là giữ lại, withdraw là rút, chỉ giống mặt chữ."),
 ("grammarPreposition","The bookshop is located directly ------- the main entrance of the train station.","opposite",["toward","between","along"],"Đối diện: opposite, không cần thêm to. Between cần hai địa điểm."),
 ("grammarWordForm","The architect presented several ------- solutions to the parking problem.","creative",["creatively","creation","creativity"],"Đứng trước danh từ solutions nên cần tính từ."),
 ("vocabCollocation","The results of the survey will remain ------- until the report is published.","confidential",["confident","considerate","reluctant"],"Remain confidential: được giữ kín. Confident là tự tin, bẫy vì chỉ khác phần đuôi."),
 ("grammarTense","All employees were asked ------- their computers before leaving the building.","to turn off",["turn off","turned off","turning off"],"Be asked to do something: được yêu cầu làm gì."),
 ("grammarConjunction","Fuel prices have risen sharply; -------, delivery charges will increase next month.","consequently",["nevertheless","otherwise","similarly"],"Giá nhiên liệu tăng dẫn đến phí giao hàng tăng: quan hệ kết quả."),
 ("vocabCollocation","Passengers with connecting flights should allow ------- time for security checks.","ample",["vast","plural","heavy"],"Ample time: dư dả thời gian. Vast tả không gian hoặc số lượng rất lớn, không đi với time ở đây."),
 ("grammarPreposition","------- to popular belief, the tower was not built by the Romans.","Contrary",["Opposite","Against","Unlike"],"Cụm cố định: contrary to popular belief, trái với điều nhiều người nghĩ. Against và unlike không đi với to."),
 ("grammarWordForm","We were ------- by the number of applications that we received for the post.","overwhelmed",["overwhelming","overwhelm","overwhelmingly"],"Chúng tôi bị choáng ngợp nên dùng quá khứ phân từ, có by theo sau."),
 ("grammarPronoun","Mr. Lund's remarks were shorter than ------- of the other speakers.","those",["them","they","which"],"Those thay cho remarks để khỏi lặp lại. Them và they không có of theo sau."),
 ("vocabCollocation","Donations to the museum have declined ------- since the tax rules were changed.","sharply",["loudly","strictly","closely"],"Decline sharply: giảm mạnh. Ba từ kia không tả mức độ tăng giảm."),
 ("grammarTense","It is essential that every visitor ------- a badge while in the laboratory.","wear",["wears","wore","is wearing"],"Sau It is essential that dùng động từ nguyên mẫu (thể giả định), không thêm s."),
 ("grammarConjunction","The committee found the proposal ------- interesting and practical.","both",["either","neither","whether"],"Cặp cố định: both A and B. Either đi với or, neither đi với nor."),
 ("vocabCollocation","After a long discussion, the board ------- to increase the training budget.","voted",["admitted","suggested","considered"],"Chỉ vote đi với to + động từ nguyên mẫu. Admit, suggest và consider đi với V-ing."),
 ("grammarWordForm","The new manager is highly ------- of her team's ideas.","supportive",["supporting","support","supporter"],"Be supportive of: ủng hộ. Highly cần một tính từ theo sau."),
 ("grammarTense","Only after the tests had been repeated ------- the results.","did the team publish",["the team published","the team did publish","published the team"],"Only after ... đứng đầu câu thì vế chính phải đảo trợ động từ lên trước chủ ngữ."),
 ("grammarPreposition","The apartment comes with a parking space ------- no extra cost.","at",["in","by","on"],"Cụm cố định: at no extra cost."),
 ("grammarConjunction","The shop will stay open late in December ------- customers can finish their holiday shopping.","so that",["in order to","as a result of","due to"],"Phía sau là mệnh đề có can, chỉ mục đích. In order to đi với động từ, hai cụm còn lại đi với danh từ."),
]

PART6 = [
("p6a", [("notice", "New floor for the indoor courts", """To All Members of Crestline Sports Club:

Our indoor courts will be closed from June 2 to June 13 while a new floor is ___(131)___. The old surface, which was laid in 1996, has become slippery and no longer meets safety standards.

During these two weeks, members may use the courts at Redhill School, ten minutes away by car. ___(132)___. Please show your membership card at the main entrance of the school.

The gym, the pool, and the café will not be ___(133)___ by the work, although you may hear some drilling in the mornings.

We expect the new floor to last for at least twenty-five years. Thank you for your patience. We look forward to ___(134)___ you back on the courts.""")], [
 ("grammarTense","","being installed",["installing","to install","installed it"],"Sàn được lắp trong khi sân đóng cửa: is being installed, bị động tiếp diễn."),
 ("textInsertSentence","","They are available every day after 5:00 P.M.",["The school was built in the same year as our club","Members under eighteen must pay a higher fee","Our own courts will stay open on weekends"],"They là các sân ở trường Redhill. Sân của câu lạc bộ thì đóng cả hai tuần."),
 ("vocabCollocation","","affected",["effected","infected","reflected"],"Be affected by: bị ảnh hưởng. Effect làm động từ là gây ra, thực hiện, bẫy rất hay gặp."),
 ("grammarWordForm","","welcoming",["welcome","welcomed","be welcomed"],"Look forward to + V-ing. To ở đây là giới từ."),
]),
("p6b", [("e-mail", "Your first chapter", """To: Takumi Endo
From: Ravenna Ortiz, Lakeshore Press
Date: June 20
Subject: Your first chapter

Dear Mr. Endo,

Thank you for sending us the first chapter of your translation. Both of our readers were impressed, ___(135)___ by the way in which you handled the jokes.

We have only one concern. In the original, the grandmother speaks in a very old-fashioned way. ___(136)___. Could you find some way of showing how different she is from them?

As we agreed, the complete manuscript is ___(137)___ on October 31. If you expect to need more time, please tell us by the end of August. We ___(138)___ to change the printing date once it has been set.

Best wishes,
Ravenna Ortiz""")], [
 ("grammarWordForm","","particularly",["particular","particulars","particularity"],"Bổ nghĩa cho cả cụm by the way nên cần trạng từ: đặc biệt là."),
 ("textInsertSentence","","In your version, she sounds just like her grandchildren",["She does not appear again until the final chapter","The jokes in this chapter should be removed","Our readers do not speak any other language"],"Them ở câu sau phải là một danh từ số nhiều chỉ người, vừa nhắc đến: grandchildren."),
 ("vocabCollocation","","due",["owed","eager","late"],"Be due on + ngày: hạn nộp. Owed là còn nợ tiền."),
 ("grammarTense","","will not be able",["were not able","have not been able","not being able"],"Once it has been set nói về tương lai nên vế chính dùng will."),
]),
("p6c", [("article", "From Bread to Beer", """WESTERHAM (October 14)—A bakery in Westerham has found an unusual use for the bread that it cannot sell. ___(139)___ throwing it away, Crumb & Co. sends about forty kilograms a day to a nearby brewery, where it replaces a third of the grain that is used to make beer.

The partnership began by chance. Baker Lionel Frey and brewer Tess Arkwright met while they were waiting for their children outside a school. ___(140)___. By the time the bell rang, they had agreed to try it.

The beer is now sold in sixty shops. Its success has ___(141)___ other local businesses to look at their own waste. A juice bar, for example, now gives its orange peel to a soap maker.

"I used to feel guilty every evening," says Frey. "Now I hardly throw ___(142)___ away.\"""")], [
 ("grammarConjunction","","Instead of",["In spite of","Because of","As a result of"],"Thay vì vứt đi thì gửi cho xưởng bia."),
 ("textInsertSentence","","He complained about waste, and she joked about using it",["The school has since moved to another town","Neither of them had ever met a baker before","The brewery had closed several years earlier"],"Câu sau they had agreed to try it cần một ý tưởng vừa được nêu ra. Frey chính là thợ bánh nên câu về baker sai."),
 ("vocabCollocation","","inspired",["admired","inquired","acquired"],"Inspire someone to do something: truyền cảm hứng. Ba từ kia chỉ giống phần đuôi và không đi với to do."),
 ("grammarPronoun","","anything",["nothing","something","none"],"Hardly đã mang nghĩa phủ định nên dùng anything. Nothing sẽ thành phủ định hai lần."),
]),
("p6d", [("letter", None, """Dear Dr. Fonseca,

I am writing to recommend Yara Holt for the position of research assistant. She ___(143)___ in my laboratory from 2021 until last month, when her contract came to an end.

Ms. Holt is careful, curious, and completely reliable. When a freezer failed one weekend, it was she ___(144)___ noticed the alarm, drove to the laboratory, and saved two years of samples. ___(145)___.

She also writes well, a skill that is rare ___(146)___ people in our field. Two of her reports were published with hardly a word changed.

I would have kept her if our funding had allowed it. Please do not hesitate to contact me if you have any questions.

Sincerely,
Professor Hugo Lindahl""")], [
 ("grammarTense","","worked",["has worked","works","had been worked"],"From 2021 until last month là khoảng thời gian đã kết thúc nên dùng quá khứ đơn."),
 ("grammarPronoun","","who",["which","whose","whom"],"Câu chẻ it was she who ...: who làm chủ ngữ của noticed."),
 ("textInsertSentence","","Nobody had asked her to do so",["The freezer was bought from another laboratory","Her samples were unfortunately lost","The alarm has never worked properly"],"To do so là chạy đến cứu mẫu cuối tuần. Câu nhấn mạnh sự tận tuỵ. Mẫu thì đã cứu được."),
 ("grammarPreposition","","among",["between","within","beside"],"Trong một nhóm nhiều người: among. Between dùng cho hai bên hoặc các đối tượng tách biệt."),
]),
]

SINGLE = [
("p7a", [("text message chain", None, """Linnea Holm (6:45 P.M.)
I'm at the airport, and there's no sign of Mr. Takeda. The arrivals hall is almost empty.

Samir Rao (6:46 P.M.)
His flight landed at 5:50. Are you holding up the board with his name?

Linnea Holm (6:47 P.M.)
I've been holding it for forty minutes. People have started to feel sorry for me.

Samir Rao (6:49 P.M.)
Which terminal are you in?

Linnea Holm (6:50 P.M.)
Terminal 1.

Samir Rao (6:51 P.M.)
Ah.

Linnea Holm (6:52 P.M.)
Oh, no. Don't tell me.

Samir Rao (6:53 P.M.)
Flights from Osaka come into Terminal 3. I should have written it down for you. There's a shuttle every five minutes.

Linnea Holm (6:54 P.M.)
Could you call him and ask him to wait in the café there? I'll be as quick as I can.

Samir Rao (6:55 P.M.)
Doing it now.""")], [
 ("readInference","Why is Ms. Holm at the airport?","To meet a visitor",["To catch a flight","To collect a package","To pick up a rental car"],"Cầm bảng tên đứng ở sảnh đến: đón ông Takeda."),
 ("readInference","At 6:52 P.M., what does Ms. Holm mean when she writes, \"Don't tell me\"?","She realizes that a mistake has been made.",["She would like to keep some news secret.","She already knows Mr. Takeda very well.","She does not need any directions."],"Cô đoán ra mình đứng nhầm nhà ga ngay khi ông Rao viết Ah."),
]),
("p7b", [("advertisement", "Wednesdays at the Copper Door", """Every Wednesday, the Copper Door seats twenty-four strangers at one long table. You choose the time, 6:00 or 8:30. We choose everything else: the menu, the music, and the person beside you.

Three courses cost $38. Drinks are extra. Please tell us about any allergies when you book, because we cannot change dishes on the night.

Come alone or with one other person. Larger groups will be split up. That is the whole point!

Places can be booked on our Web site from noon each Thursday for the following week, and they are usually gone within an hour. If you cannot come after all, pass your place on to a friend. We do not give refunds.""")], [
 ("readInference","What is suggested about the purpose of the event?","It helps people to meet each other.",["It raises money for a charity.","It introduces a new chef.","It is meant for large families."],"Người lạ ngồi chung một bàn, nhóm đông thì bị tách ra: That is the whole point."),
 ("readScanning","What should guests who have allergies do?","Mention them in advance",["Bring their own food","Choose from a special menu","Call on Wednesday morning"],"Please tell us about any allergies when you book."),
]),
("p7c", [("notice", "Bees on the roof", """To All Tenants of the Ashgrove Building:

From April 12, four beehives will stand on the roof of our building. They belong to Rooftop Honey, a company that looks after hives on thirty buildings in the city. The bees fly upward and feed in the parks, so you are unlikely to notice them.

The terrace on the eighth floor will stay open. The door to the roof itself, however, will be locked from now on. Only the beekeeper, Anton Weiss, and our caretaker have keys.

If you are allergic to bee stings, please tell the building office so that a medical kit can be kept on your floor.

In September, every tenant will receive a jar of honey. Should you wish to buy more, Mr. Weiss will have a stand in the lobby on the last Friday of that month.""")], [
 ("readScanning","What will change for tenants?","They will no longer be able to go onto the roof.",["They will pay slightly more for their apartments.","They will have to share a terrace with a company.","They will enter the building through another door."],"Cửa lên mái bị khoá, chỉ người nuôi ong và người trông nhà có chìa. Sân thượng tầng tám vẫn mở."),
 ("readScanning","Why might a tenant contact the building office?","To report an allergy",["To order extra honey","To borrow a key","To complain about noise"],"If you are allergic to bee stings, please tell the building office. Mua thêm mật thì gặp ông Weiss."),
]),
("p7d", [("e-mail", "Your Aldgate coat", """To: Isolde Marchetti
From: Fenwick & Rowe Customer Care
Date: November 12
Subject: Your Aldgate coat

Dear Ms. Marchetti,

Thank you for the photograph. We can tell that your coat is an Aldgate, a model that we made between 2004 and 2007. Sadly, we no longer have the original buttons, but we can suggest two solutions.

Our workshop could make a copy of the missing one. This would cost $15 and take ten days, and you would need to lend us one of the others. Or we could send you a full set of six in a similar style, at no charge, which any tailor could sew on.

It is a pleasure to see one of our coats still in use after so many years. Would you allow us to show your photograph on our Web site? If so, we would be glad to send you a $50 voucher.

Kind regards,
Piers Calloway""")], [
 ("readInference","What is wrong with Ms. Marchetti's coat?","It has lost a button.",["It has changed color.","It does not fit her.","It has not been delivered."],"A copy of the missing one, one là button."),
 ("readScanning","What would Ms. Marchetti receive in return for the use of a photograph?","A gift voucher",["A set of buttons","A new coat","A free repair"],"We would be glad to send you a $50 voucher. Bộ cúc là một phương án sửa áo, không liên quan đến ảnh."),
]),
("p7e", [("Web page", "Stonebridge Auctions: Selling with Us", """1. Show us your item. Bring it to our free valuation day, on the first Tuesday of each month, or send us three photographs. Our experts will suggest a starting price.

2. Agree on terms. We keep 15 percent of the final price. If your item does not sell, you pay nothing, but it must be collected within fourteen days. After that, we charge $5 per day for storage.

3. Set a reserve. You may name a secret price below which we will not sell. We advise against setting it too high. An item that has failed to sell once is usually harder to sell a second time.

4. Watch the sale. Auctions are held every second Saturday and are shown live on our Web site. You are welcome to attend, but you may not bid on your own item.

5. Get paid. We will transfer the money 21 days after the sale.""")], [
 ("readScanning","What is indicated about the valuation of items?","It does not cost anything.",["It is done at the seller's home.","It takes place every second Saturday.","It requires a written application."],"Free valuation day. Thứ Bảy cách tuần là ngày đấu giá."),
 ("readScanning","Why does the Web page advise against a high reserve?","An unsold item is difficult to sell later.",["Buyers are told about it before the sale.","The company charges more for expensive items.","It delays the payment to the seller."],"An item that has failed to sell once is usually harder to sell a second time."),
 ("readScanning","What could lead to an additional charge?","Leaving an unsold item for too long",["Sending photographs by mail","Attending an auction in person","Changing the starting price of an item"],"Quá mười bốn ngày không đến lấy thì mất 5 đô mỗi ngày tiền gửi kho."),
]),
("p7f", [("article", "The Slow Way to Marlhaven", """MARLHAVEN (March 17)—The coffee that came ashore in Marlhaven on Sunday had been at sea for 41 days. A container ship would have brought it in twelve. Its buyers are delighted.

The coffee crossed the Atlantic aboard the Petrel, a sailing ship that was built in 1921 and restored by its captain, Eleni Vassos. It holds 35 tons of cargo, less than two large trucks, and burns almost no fuel. "We're not trying to replace container ships," Vassos says. "We're trying to make people curious about them."

Curiosity, it seems, has a price. A bag of Petrel coffee costs $19, nearly twice the usual amount, yet the last cargo sold out in nine days. Each bag carries a number. Customers who type it into a Web site can see where the ship was on any day of the crossing and read the crew's diary.

The Petrel will sail again in May, this time with olive oil. There is also room for eight paying passengers, who are expected to help with the work. The waiting list, Vassos admits, is longer than the ship.""")], [
 ("readScanning","What is indicated about the voyage?","It was slower than most deliveries of its kind.",["It was the first one that the ship had made.","It ended earlier than the captain expected.","It was made in unusually bad weather."],"41 ngày so với 12 ngày của tàu container."),
 ("readVocabInContext","In the article, the word \"carries\" in paragraph 3 is closest in meaning to","displays",["transports","supports","delivers"],"Each bag carries a number: trên túi có in số. Transports là nghĩa chở hàng, bẫy vì cả bài nói về tàu."),
 ("readInference","What is suggested about the passengers?","There are more applicants than places.",["They travel free of charge.","They do not have to work.","They are mostly coffee buyers."],"Chỉ tám chỗ mà danh sách chờ dài hơn cả con tàu."),
]),
("p7g", [("letter", None, """Dear Ms. Nakagawa,

On behalf of Brightwater Hospital, I would like to invite you to paint a mural in our children's ward. — [1] —. Our young patients walk along it on their way to the X-ray room, and many of them are frightened. We saw the whale that you painted at the Fenton swimming pool last year, and we would love to have something in the same spirit. — [2] —.

The paint must have no strong odor, and the work would have to be done between 7:00 P.M. and 6:00 A.M. We realize that these conditions are unusual. — [3] —. We can offer a fee of $4,000 and will, of course, pay for all materials.

One of our nurses has suggested that the children might help to choose the animals. — [4] —. If the project appeals to you, please call me, and I will arrange for you to visit. The ward is at its quietest on Sunday afternoons.

Sincerely,
Dr. Abel Hartwig""")], [
 ("readPurpose","Why did Dr. Hartwig write to Ms. Nakagawa?","To offer her some work",["To thank her for a donation","To ask her to visit a patient","To describe a new swimming pool"],"Mời vẽ tranh tường, có thù lao 4.000 đô. Bức cá voi ở hồ bơi là tác phẩm cũ."),
 ("readScanning","What is one condition of the project?","It must be done at night.",["It must be finished by Sunday.","It must include a whale.","It must be approved by the children."],"Between 7:00 P.M. and 6:00 A.M."),
 slot(1,"The corridor there is thirty meters long and, at present, entirely gray.","Câu sau viết walk along it, it phải là hành lang. There là khoa nhi vừa nhắc ở câu đầu."),
]),
("p7h", [("online chat discussion", None, """Beatriz Luna (8:15 A.M.)
Morning. The forecast for Saturday's outdoor concert has changed. There's now a 70 percent chance of rain after four.

Cormac Daly (8:16 A.M.)
It was 20 percent yesterday!

Beatriz Luna (8:17 A.M.)
I know. We have until noon to tell the Grain Hall whether we want it. After that, they'll offer it to someone else.

Cormac Daly (8:18 A.M.)
We've sold 640 tickets, and the hall holds 500. So that's that.

Hiromi Abe (8:20 A.M.)
Not necessarily. The orchestra could play twice, at two and at five.

Beatriz Luna (8:22 A.M.)
Would they agree?

Hiromi Abe (8:23 A.M.)
Their contract allows for two performances a day, as long as there's an hour between them.

Cormac Daly (8:25 A.M.)
And the ticket holders? They'd need to choose a time. I could send out an e-mail with a link.

Beatriz Luna (8:26 A.M.)
Good, but not before we've heard from the orchestra. Hiromi, can you reach them this morning?

Hiromi Abe (8:27 A.M.)
The manager's always up early. I'll call now.""")], [
 ("readInference","What must the writers decide by noon?","Where to hold a concert",["How much to charge for tickets","Which orchestra to hire","When to print a program"],"Có chuyển vào Grain Hall hay không, vì trời có thể mưa."),
 ("readInference","At 8:18 A.M., what does Mr. Daly most likely mean when he writes, \"So that's that\"?","He thinks that the hall is not an option.",["He is satisfied with the ticket sales.","He believes that the weather will improve.","He has already signed a contract."],"640 vé mà hội trường chỉ 500 chỗ. Ms. Abe đáp Not necessarily, tức là phản bác ý đó."),
 ("readScanning","What does Ms. Abe propose?","Holding two performances",["Selling fewer tickets","Renting a larger hall","Moving the event to Sunday"],"The orchestra could play twice, at two and at five."),
 ("readScanning","What does Ms. Luna ask Mr. Daly to wait to do?","Write to ticket holders",["Sign a contract","Call the orchestra","Check the forecast"],"Good, but not before we've heard from the orchestra: chờ dàn nhạc đồng ý rồi mới gửi e-mail."),
]),
("p7i", [("article", "Stamps Are the Easy Part", """When the post office in Nethercombe (population 312) closed in 2017, the nearest place to mail a parcel was 26 kilometers away. — [1] —. Villagers wrote letters of protest. "Which we then had to drive 26 kilometers to post," notes Hilary Stroud, a retired accountant.

Stroud had a better idea. She persuaded 140 households to put in $200 each and bought the building. The counter reopened in 2018, but nobody expected stamps to pay the bills. — [2] —. So the villagers added a café, then a shop selling local cheese, then a room with fast Internet where people could work. Last year, stamps brought in just 8 percent of the income.

The staff consists of one paid manager and 31 volunteers, each of whom works half a day a week. The arrangement has had an effect that no one foresaw. "Before, I knew perhaps thirty people here," says volunteer Gus Prewitt. "Now I can't walk my dog in under an hour." — [3] —.

Other villages have taken note. Stroud has spoken in nineteen of them, always with the same warning. Do not begin with the building, she says. Begin with a list of the people who have promised to help. — [4] —. "Walls are easy," she says. "It's Tuesday mornings that are hard.\"""")], [
 ("readPurpose","What is the article mainly about?","How a community saved a local service",["Why fewer people are sending letters","How a village attracted more tourists","Why an accountant changed her career"],"Dân làng góp tiền mua lại bưu điện và tự vận hành."),
 ("readVocabInContext","In the article, the word \"foresaw\" in paragraph 3 is closest in meaning to","anticipated",["supervised","preferred","noticed"],"An effect that no one foresaw: không ai lường trước. Noticed là nhận thấy sau khi việc đã xảy ra."),
 ("readScanning","What is indicated about the income of the post office?","Most of it comes from other activities.",["It is shared among 140 households.","It is used to pay 31 employees.","It has fallen since 2018."],"Tem chỉ mang về 8 phần trăm, còn lại là quán cà phê, cửa hàng và phòng làm việc."),
 slot(4,"If it is shorter than two pages, she tells them to wait a year.","It là danh sách người hứa giúp, vừa nhắc ngay trước vị trí [4]. Them là các làng khác."),
]),
("p7j", [("e-mail", "Three days in your station", """To: Ingrid Falk, Manager, Tolland Station
From: Marcus Oduya
Date: May 7
Subject: Three days in your station

Dear Ms. Falk,

Thank you for letting me spend three days in your station. As you requested, I looked at why so many passengers ask your staff for directions, about 900 a day by my count.

You told me that you believed there were too few signs. I would say that there are too many. Between the main entrance and Platform 1, I counted 64. Two arrows to the restrooms point in opposite directions. Both are correct, as it happens, but travelers do not know that. People in a hurry do not read. They follow the first thing that looks certain.

On the second day, with your permission, I covered forty of the signs with brown paper. The number of questions fell by a third. On the third day, I added a yellow line on the floor from the entrance to the platforms, and it fell by half again.

I would therefore remove about two-thirds of the signs and make the yellow line permanent. The total would come to around $18,000. I know that your board is also considering digital screens, which would cost a good deal more. I would wait with those. They may turn out to be unnecessary.

There is one group that a yellow line does not help. Visitors with poor eyesight need something that they can feel or hear. I would like to discuss this with the local association for the blind before I write my final report, which you will have by June 1.

With best wishes,
Marcus Oduya""")], [
 ("readPurpose","What was Mr. Oduya asked to find out?","Why travelers need help",["How to attract more passengers","Where to build a platform","How staff members spend their time"],"I looked at why so many passengers ask your staff for directions."),
 ("readScanning","What does Mr. Oduya say about the signs?","There are more than necessary.",["They are covered with paper.","Most of them are incorrect.","They are too small to read."],"I would say that there are too many. Che giấy chỉ là thử nghiệm ngày thứ hai."),
 ("readInference","What does Mr. Oduya suggest about digital screens?","The board should not buy them yet.",["They would cost about $18,000.","They should replace the yellow line.","They are popular with travelers."],"I would wait with those. 18.000 đô là chi phí gỡ biển và kẻ vạch vàng."),
 ("readScanning","What will Mr. Oduya most likely do before June 1?","Consult a local organization",["Repaint the platforms","Train some staff members","Speak at a board meeting"],"Discuss this with the local association for the blind before I write my final report."),
]),
]

MULTI = [
("p7k", [("letter", "Marlow Eye Clinic", """Dear Mr. Hobbs,

Your appointment with Dr. Celia Brandao has been booked for Tuesday, October 7, at 10:20 A.M. Please arrive fifteen minutes early to fill out a form, and bring your current glasses.

During the examination, we will put drops in your eyes. These will make your vision blurred for up to four hours, so you must not drive yourself home. The visit takes about ninety minutes.

If you need to change the date, please let us know at least two working days beforehand. Patients who cancel later than that are charged $40.

Marlow Eye Clinic"""),
("e-mail", "Appointment on Tuesday", """To: Marlow Eye Clinic
From: Desmond Hobbs
Date: Thursday, October 2
Subject: Appointment on Tuesday

Hello,

I have tried to call three times, but the line is always busy, so I hope that an e-mail will do.

I have an appointment with Dr. Brandao on Tuesday. My daughter had promised to drive me, but she now has to be in court that morning. (She is a lawyer.) She is free on Wednesday and Thursday. Is there anything on either day? If not, I will keep the appointment on Tuesday and take the bus, although it is a fifty-minute ride each way.

I should also mention that I stepped on my glasses last week and have been wearing an old pair from 2015. Should I bring those, the broken ones, or both?

Desmond Hobbs""")], [
 ("readScanning","What is Mr. Hobbs asked to do when he arrives?","Complete a form",["Pay a fee","Remove his glasses","Call the clinic"],"Arrive fifteen minutes early to fill out a form."),
 ("readCrossReference","Why does Mr. Hobbs need someone to drive him?","He will not be able to see clearly.",["His car is being repaired.","He has never learned to drive.","There is no bus to the clinic."],"Thuốc nhỏ mắt làm mờ mắt đến bốn tiếng. Xe buýt thì có, chỉ là lâu."),
 ("readCrossReference","What is most likely true about Mr. Hobbs's request to change the date?","It was made in time.",["It will cost him $40.","It was made by telephone.","It has already been refused."],"Viết thứ Năm 2/10 cho lịch thứ Ba 7/10: còn thứ Sáu và thứ Hai, đủ hai ngày làm việc."),
 ("readInference","What does Mr. Hobbs indicate about his glasses?","The pair he usually wears is broken.",["He left them on a bus.","He bought them last week.","He needs them only for driving."],"I stepped on my glasses last week. Đang đeo tạm cặp kính năm 2015."),
 ("readScanning","What will Mr. Hobbs do if no other day is available?","Use public transportation",["Ask his daughter to come","Cancel the appointment","Drive himself home"],"I will keep the appointment on Tuesday and take the bus."),
]),
("p7l", [("minutes", "Larkhill Street Residents' Association: June 11", """Fourteen residents were present. Philippa Nwosu led the meeting.

1. Street party. This will be held on Saturday, July 19. Duncan Ames will ask the city for permission to close the street.

2. Trees. The city has offered us twelve trees at no charge if we water them for the first two years. The offer was accepted by eleven votes to three. Sabine Koch will draw up a watering schedule.

3. Speeding cars. Several residents would like speed bumps. Mr. Ames pointed out that the city considers these only if at least 60 percent of households sign a petition. Ms. Nwosu will take one from door to door.

4. The next meeting will be held on July 9 at 7:00 P.M."""),
("e-mail", "Three things", """To: Philippa Nwosu
From: Duncan Ames
Date: June 27
Subject: Three things

Hi, Philippa,

First, the city called about the party. Because of roadworks on Mill Lane, buses will be using our street on the day that we chose. They suggested the Saturday after that instead, and I said yes. Would you let everyone know?

Second, I hear that 41 of our 60 households have signed. That is more than enough, so I would hand it in right away. The council meets on July 3 and then not again until September.

Third, I will be in Norway when we meet on the ninth, so Sabine will speak for me. She asked me to tell you that three people have missed their watering days and that the two trees outside number 40 look rather sad.

Duncan""")], [
 ("readScanning","What is indicated about the trees?","They were provided by the city.",["They were paid for by residents.","They will be planted in two years.","They were rejected by most residents."],"The city has offered us twelve trees at no charge."),
 ("readCrossReference","When will the street party most likely be held?","On July 26",["On July 3","On July 9","On July 19"],"Lịch cũ là thứ Bảy 19/7, dời sang thứ Bảy kế tiếp: 26/7.",3),
 ("readCrossReference","What does Mr. Ames advise Ms. Nwosu to submit right away?","A request for speed bumps",["A plan for some roadworks","A schedule for watering trees","An application for a party"],"41 trên 60 hộ đã ký, vượt mức 60 phần trăm. Thứ cần chữ ký là đơn xin gờ giảm tốc."),
 ("readCrossReference","What is suggested about the schedule that Ms. Koch prepared?","Some residents have not followed it.",["It has not been completed yet.","It will be changed in September.","It covers only two trees."],"Sabine Koch lập lịch tưới, và ba người đã bỏ phiên của mình."),
 ("readScanning","Why will Mr. Ames miss the next meeting?","He will be abroad.",["He will be moving to another street.","He has to meet with the council.","He will be watering some trees."],"I will be in Norway when we meet on the ninth."),
]),
("p7m", [("Web page", "Canopy Hire: Our Tents", """Small, up to 40 guests: $280
Medium, up to 80 guests: $450
Large, up to 150 guests: $720
Grand, up to 250 guests: $1,100

These prices are for one day and include setting up and taking down. Each additional day costs half of the first.

Extras: lights $60, floor $2 per guest, heaters $35 each.

Our truck needs a path at least two meters wide.

For your safety, we will not put up a tent if the wind is stronger than 50 kilometers per hour. In that case, you will receive a full refund."""),
("e-mail", "Tent for June 14", """To: Canopy Hire
From: Ottoline Price
Date: April 3
Subject: Tent for June 14

Hello,

My firm is turning fifty, and we would like to celebrate in our garden on Saturday, June 14. We are inviting 120 people. We would like to keep the tent on Sunday as well for a family lunch.

The party will go on after dark, so we will need lights. The grass is soft, and several of our guests use walking sticks, so a floor would be wise. We should not need any heaters in June.

The only way into the garden is through a gate that is 1.8 meters wide. Is that a problem?

Ottoline Price"""),
("e-mail", "RE: Tent for June 14", """To: Ottoline Price
From: Kasper Lindholm, Canopy Hire
Date: April 4
Subject: RE: Tent for June 14

Dear Ms. Price,

Thank you for your message, and congratulations. We can carry everything in by hand, but we would need three more workers, for which I would have to add $90. I have attached a full quote. If you are happy with it, please send a deposit by April 20, as June is our busiest month.

You wrote that you would not need heaters. I grew up in your valley, and I remember wearing a coat to parties in June. I could bring two and charge you for them only if you turn them on.

Kasper Lindholm""")], [
 ("readScanning","What is included in the price of a tent?","Setting it up",["Lights","A floor","Heating"],"Include setting up and taking down. Ba thứ kia đều nằm trong mục Extras."),
 ("readCrossReference","How much will Ms. Price most likely pay for the tent itself?","$1,080",["$720","$1,100","$1,440"],"120 khách nên cần cỡ Large, 720 đô. Ngày thứ hai tính một nửa là 360, tổng 1.080 đô.",1),
 ("readCrossReference","Why does Mr. Lindholm need more workers?","His truck cannot enter the garden.",["The ground in the garden is too soft.","The tent has to be put up overnight.","Some of his staff will be on vacation."],"Cổng rộng 1,8 mét, xe tải cần hai mét, nên phải khiêng tay."),
 ("readInference","What does Mr. Lindholm imply about June evenings in the valley?","They can be cold.",["They are often windy.","They are popular for weddings.","They are lighter than in the city."],"I remember wearing a coat to parties in June, rồi đề nghị mang sẵn máy sưởi."),
 ("readCrossReference","What will most likely happen if there is a very strong wind on June 14?","Ms. Price will get her money back.",["The party will be moved to Sunday.","A smaller tent will be put up.","The deposit will be kept."],"Gió trên 50 km/h thì không dựng lều và hoàn tiền toàn bộ."),
]),
("p7n", [("program guide", "Radio Calder 92.4: Weekday Evenings", """6:00 News and Traffic, with Joel Stone
7:00 Money Matters, with Anika Rowe. Experts answer your questions about saving and taxes.
8:00 Calder Voices, with Sunil Perera. Conversations with people who live here.
9:00 Jazz Till Late, with Marguerite Dell

You can hear our programs again on our Web site for fourteen days, except those that consist mainly of music."""),
("e-mail", "Swimming at eighty", """To: Radio Calder
From: Tobias Wren
Date: March 19
Subject: Swimming at eighty

Dear Radio Calder,

Last Thursday, March 13, I was driving home a little after eight when I heard a woman describe how she had taught her eighty-year-old father to swim. I was laughing so hard that I had to pull over. Then I got home and missed the ending. I would love to hear it, but I know neither the name of the program nor the name of the guest.

Also, is Ms. Dell's show available online? I start work at nine in the evening, five nights a week, and it is the one thing that I miss.

Tobias Wren"""),
("e-mail", "RE: Swimming at eighty", """To: Tobias Wren
From: Sunil Perera
Date: March 20
Subject: RE: Swimming at eighty

Dear Mr. Wren,

The guest was Greta Lomax, who runs the swimming school on Harbor Street. You will be glad to know that her father is now learning to dive. You have one more week to listen to the program online.

I passed your other question on to Marguerite. She is sorry that the rule cannot be changed, but for listeners who work at night, she sends out a weekly e-mail with everything that she has played. Shall I add you to the list?

Finally, we are always looking for guests. A man who works while the rest of us are asleep must have some stories to tell. Would you consider joining me one evening?

Sunil Perera""")], [
 ("readCrossReference","What program was Mr. Wren listening to on March 13?","Calder Voices",["News and Traffic","Money Matters","Jazz Till Late"],"A little after eight, và người trả lời thư là Sunil Perera, người dẫn chương trình lúc 8 giờ.",2),
 ("readScanning","Why did Mr. Wren stop his car?","He was laughing too much to drive.",["He wanted to call the station.","He had arrived at his workplace.","He needed to write down a name."],"I was laughing so hard that I had to pull over."),
 ("readCrossReference","Why is Ms. Dell's program not available online?","It is made up mostly of music.",["It is longer than the others.","It is broadcast too late at night.","It has not been recorded."],"Jazz Till Late là chương trình nhạc, thuộc diện except those that consist mainly of music."),
 ("readScanning","What does Ms. Dell offer to people who work at night?","A list of what she has played",["A recording of her program","An earlier broadcast","A visit to the station"],"A weekly e-mail with everything that she has played."),
 ("readInference","What does Mr. Perera invite Mr. Wren to do?","Appear on a program",["Attend a swimming class","Apply for a job at the station","Recommend another listener"],"We are always looking for guests ... Would you consider joining me one evening?"),
]),
("p7o", [("policy summary", "Trailsafe Travel Insurance", """Plans
Weekend (up to 4 days): $18
Standard (up to 21 days): $45
Explorer (up to 60 days): $95

What we cover
Late arrival: $60 if you arrive more than six hours late, $150 if more than twelve
Lost bags: up to $1,000. Cameras and computers are covered only by the Explorer plan.
Illness: the full cost of your trip if you have to cancel

Business trips are not covered by any plan.
Claims must be sent within 30 days of your return."""),
("claim form", "Trailsafe: Claim 20518", """Name: Ramona Ilic
Plan: Explorer
Trip: Lima, April 2 to May 10

Reasons for claim
1. My flight to Lima on April 2 arrived eight hours late.
2. My bag was lost on the flight home. It contained a camera ($640) and hiking boots ($120).

Enclosed: letter from the airline, boarding pass, receipt for the camera
Date: May 28"""),
("e-mail", "Claim 20518", """To: Ramona Ilic
From: Trailsafe Claims Department
Date: June 5
Subject: Claim 20518

Dear Ms. Ilic,

The payment for your late arrival has been approved and will reach you within a week.

As for the bag, the airline confirms that it was lost, and we have your receipt for the camera. We have nothing for the boots. If you no longer have the receipt, a bank statement or even a photograph of you wearing them would be enough.

One further question. According to your boarding pass, your ticket was bought by a company, Andes Textiles. Could you tell us about the purpose of your trip? I am sure that there is a simple explanation, but we have to ask.

Please reply by June 19.

Gideon Marsh""")], [
 ("readCrossReference","How much will Ms. Ilic receive for her late arrival?","$60",["$45","$95","$150"],"Trễ tám tiếng: hơn sáu nhưng chưa đến mười hai tiếng nên được 60 đô.",1),
 ("readCrossReference","What is suggested about Ms. Ilic's camera?","It is covered by her plan.",["It was found by the airline.","It was a gift from a company.","It was bought in Lima."],"Máy ảnh chỉ được bảo hiểm trong gói Explorer, đúng gói cô mua."),
 ("readCrossReference","What is indicated about Ms. Ilic's claim?","It was submitted on time.",["It was sent without a boarding pass.","It was made before she returned.","It has been rejected in full."],"Về ngày 10/5, gửi ngày 28/5, trong hạn 30 ngày."),
 ("readScanning","What is Ms. Ilic asked to provide?","Evidence that she owned some boots",["A second letter from the airline","A photograph of her camera","The number of her bank account"],"Sao kê hoặc ảnh cô đang đi đôi giày đó đều được."),
 ("readCrossReference","Why does Mr. Marsh most likely ask about the purpose of the trip?","Some trips are not insured.",["The trip was longer than allowed.","The ticket was unusually expensive.","The airline asked for more details."],"Vé do công ty mua, mà quy định ghi không gói nào bảo hiểm cho chuyến công tác."),
]),
]
