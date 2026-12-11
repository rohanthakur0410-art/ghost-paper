"""The question bank.

Each line is:  topic | setter | difficulty | question
Add or remove lines freely - nothing else in the project cares how many there are.
"""

RAW = """
Biology|S01|easy|Which organelle is called the powerhouse of the cell?
Biology|S02|easy|Which gas do plants take in for photosynthesis?
Biology|S03|easy|Which blood cells carry oxygen around the body?
Biology|S04|easy|Which vitamin does skin make when exposed to sunlight?
Biology|S05|easy|What is the largest organ of the human body?
Biology|S06|easy|Which part of a plant carries water up from the roots?
Biology|S07|easy|What is the normal human body temperature in Celsius?
Biology|S08|easy|Which organ filters waste out of the blood?
Biology|S09|medium|Which enzyme starts the digestion of starch in the mouth?
Biology|S10|medium|Which cell division produces four haploid cells?
Biology|S11|medium|Which hormone lowers blood glucose after a meal?
Biology|S12|medium|What is the main job of a ribosome inside a cell?
Biology|S13|medium|Which blood group is called the universal donor?
Biology|S14|medium|Which structure controls what enters and leaves a cell?
Biology|S15|medium|Why do arteries have thicker walls than veins?
Biology|S16|hard|Which stage of aerobic respiration produces the most ATP?
Biology|S17|hard|Why is DNA replication described as semi-conservative?
Biology|S18|hard|How does a competitive inhibitor slow down an enzyme?
Biology|S19|hard|Which part of the nephron reabsorbs most of the filtered water?
Biology|S20|hard|How does the sodium-potassium pump set up a nerve impulse?
Physics|S01|easy|What is the SI unit of force?
Physics|S02|easy|What does a voltmeter measure?
Physics|S03|easy|Which colour of visible light has the longest wavelength?
Physics|S04|easy|What force pulls objects towards the Earth?
Physics|S05|easy|What is the unit of electrical resistance?
Physics|S06|easy|Which type of mirror is used in a vehicle headlight?
Physics|S07|easy|What is the SI unit of power?
Physics|S08|easy|Which quantity does a stopwatch measure?
Physics|S09|medium|What happens to resistance when two resistors are connected in parallel?
Physics|S10|medium|State Newton's third law in one line.
Physics|S11|medium|What is the work done when force is perpendicular to displacement?
Physics|S12|medium|How does a transformer change voltage?
Physics|S13|medium|What is the relation between time period and frequency?
Physics|S14|medium|Which quantity is conserved in an elastic collision?
Physics|S15|medium|Why does a convex lens converge light?
Physics|S16|hard|Derive the expression for the time of flight of a projectile.
Physics|S17|hard|What does the divergence of a magnetic field being zero tell you?
Physics|S18|hard|How does the photoelectric effect show light behaving as particles?
Physics|S19|hard|What is the difference between drift velocity and thermal velocity?
Physics|S20|hard|Why does the entropy of an isolated system never decrease?
Chemistry|S01|easy|What is the chemical formula of common table salt?
Chemistry|S02|easy|What is the pH of a neutral solution at room temperature?
Chemistry|S03|easy|Which gas is released when an acid reacts with a metal?
Chemistry|S04|easy|What is the atomic number of carbon?
Chemistry|S05|easy|Which element is the most abundant in the Earth's crust?
Chemistry|S06|easy|What is the common name of sodium bicarbonate?
Chemistry|S07|easy|How many electrons does a hydrogen atom have?
Chemistry|S08|easy|Which gas turns limewater milky?
Chemistry|S09|medium|What is the oxidation state of manganese in potassium permanganate?
Chemistry|S10|medium|What is Le Chatelier's principle?
Chemistry|S11|medium|Why does benzene undergo substitution rather than addition?
Chemistry|S12|medium|What is the difference between an ionic and a covalent bond?
Chemistry|S13|medium|What is the molar volume of a gas at standard temperature and pressure?
Chemistry|S14|medium|Which bond holds the two strands of DNA together?
Chemistry|S15|medium|What is the difference between a strong and a weak acid?
Chemistry|S16|hard|Why is the second ionisation energy of magnesium higher than the first?
Chemistry|S17|hard|What is the hybridisation of carbon in ethyne?
Chemistry|S18|hard|How does a buffer solution resist a change in pH?
Chemistry|S19|hard|Why is the boiling point of water higher than that of hydrogen sulphide?
Chemistry|S20|hard|How does a catalyst change the rate without changing the equilibrium?
Maths|S01|easy|What is the value of sin 30 degrees?
Maths|S02|easy|What is the derivative of x squared?
Maths|S03|easy|What is the sum of the interior angles of a triangle?
Maths|S04|easy|What is the square root of 144?
Maths|S05|easy|What is the formula for the area of a circle?
Maths|S06|easy|What is the value of 7 factorial?
Maths|S07|easy|What is the slope of a horizontal line?
Maths|S08|easy|What is the value of cos 0 degrees?
Maths|S09|medium|What is the derivative of ln x?
Maths|S10|medium|What is the integral of 1 by x with respect to x?
Maths|S11|medium|State the Pythagoras theorem.
Maths|S12|medium|What is the sum of the first n natural numbers?
Maths|S13|medium|What does the discriminant of a quadratic tell you?
Maths|S14|medium|What is the determinant of a two by two identity matrix?
Maths|S15|medium|What is the probability of getting a head on a fair coin?
Maths|S16|hard|Find the maximum value of sin x plus cos x.
Maths|S17|hard|What is the derivative of x to the power x?
Maths|S18|hard|State the mean value theorem.
Maths|S19|hard|What is the sum of an infinite geometric series with ratio one half?
Maths|S20|hard|Show that the square root of two is irrational.
History|S01|easy|In which year did India gain independence?
History|S02|easy|Who was the first Prime Minister of India?
History|S03|easy|Which war ended with the Treaty of Versailles?
History|S04|easy|Who built the Taj Mahal?
History|S05|easy|Which empire was ruled from Constantinople after 1453?
History|S06|easy|Who led the Salt March in 1930?
History|S07|easy|In which year did the Second World War end?
History|S08|easy|Who was the first President of the United States?
History|S09|medium|What was the main aim of the Non-Cooperation Movement?
History|S10|medium|Which event is considered the start of the French Revolution?
History|S11|medium|What was the Rowlatt Act of 1919?
History|S12|medium|Why did the Roman Empire split into east and west?
History|S13|medium|What was the significance of the Battle of Plassey?
History|S14|medium|What was the Marshall Plan?
History|S15|medium|Who founded the Indian National Congress and when?
History|S16|hard|How did the Treaty of Versailles contribute to the rise of Nazism?
History|S17|hard|What were the main features of the Permanent Settlement of 1793?
History|S18|hard|How did the Moderates and the Extremists differ inside the Congress?
History|S19|hard|How did the Industrial Revolution change the Indian textile trade?
History|S20|hard|Why did the Cold War stay cold in Europe?
Geography|S01|easy|Which is the longest river in India?
Geography|S02|easy|What is the capital of Australia?
Geography|S03|easy|Which line divides the Earth into northern and southern hemispheres?
Geography|S04|easy|Which ocean is the largest?
Geography|S05|easy|What is the highest mountain peak in the world?
Geography|S06|easy|Which state in India has the longest coastline?
Geography|S07|easy|What causes tides in the sea?
Geography|S08|easy|Which is the largest desert in the world?
Geography|S09|medium|What is the difference between weather and climate?
Geography|S10|medium|Which winds bring the monsoon to India?
Geography|S11|medium|What is the Coriolis effect?
Geography|S12|medium|Why does the Deccan plateau get little rain?
Geography|S13|medium|What is a delta and how is it formed?
Geography|S14|medium|Which soil type is best for cotton?
Geography|S15|medium|What is the difference between a national park and a wildlife sanctuary?
Geography|S16|hard|How does El Nino affect the Indian monsoon?
Geography|S17|hard|Why do cyclones form over warm oceans and not over land?
Geography|S18|hard|How is a rain shadow region created?
Geography|S19|hard|What is the difference between a rift valley and a fold mountain?
Geography|S20|hard|How does groundwater depletion affect land subsidence?
Computer Science|S01|easy|What does CPU stand for?
Computer Science|S02|easy|What is the time complexity of binary search?
Computer Science|S03|easy|What does RAM stand for?
Computer Science|S04|easy|Which data structure works on first in first out?
Computer Science|S05|easy|What is the binary value of the decimal number ten?
Computer Science|S06|easy|What does HTTP stand for?
Computer Science|S07|easy|What is the purpose of a compiler?
Computer Science|S08|easy|How many bits are there in one byte?
Computer Science|S09|medium|What is the difference between a process and a thread?
Computer Science|S10|medium|What is a hash collision?
Computer Science|S11|medium|What does ACID mean in databases?
Computer Science|S12|medium|What is the difference between TCP and UDP?
Computer Science|S13|medium|What is the time complexity of quicksort on average?
Computer Science|S14|medium|What is a deadlock and what causes it?
Computer Science|S15|medium|What is the difference between a stack and a queue?
Computer Science|S16|hard|How does public key encryption actually work?
Computer Science|S17|hard|What is Shamir's secret sharing?
Computer Science|S18|hard|Why is a hash table lookup constant time on average?
Computer Science|S19|hard|What is the difference between a database index and a materialised view?
Computer Science|S20|hard|How does a MAC address differ from an IP address?
Economics|S01|easy|What is inflation?
Economics|S02|easy|Who is the current governor of the Reserve Bank of India?
Economics|S03|easy|What does GDP stand for?
Economics|S04|easy|What is a budget deficit?
Economics|S05|easy|What is the currency of Japan?
Economics|S06|easy|What is meant by demand?
Economics|S07|easy|What is a subsidy?
Economics|S08|easy|Which sector employs the most people in India?
Economics|S09|medium|What is the difference between direct and indirect tax?
Economics|S10|medium|What is the repo rate?
Economics|S11|medium|What is elasticity of demand?
Economics|S12|medium|What is the difference between fiscal and monetary policy?
Economics|S13|medium|What is a current account deficit?
Economics|S14|medium|How does a fall in the rupee affect imports?
Economics|S15|medium|What is the role of the GST Council?
Economics|S16|hard|Explain the crowding out effect in government spending.
Economics|S17|hard|How does the Phillips curve relate inflation and unemployment?
Economics|S18|hard|What is purchasing power parity and what are its limits?
Economics|S19|hard|Why does a central bank raise rates to control inflation?
Economics|S20|hard|What is the difference between a recession and a depression?
English|S01|easy|What is the plural of child?
English|S02|easy|Which word class is the word quickly?
English|S03|easy|What is the past tense of the verb go?
English|S04|easy|What is a synonym for happy?
English|S05|easy|What is an antonym for difficult?
English|S06|easy|Which punctuation mark ends a question?
English|S07|easy|What is the subject in the sentence the dog chased the cat?
English|S08|easy|What does the idiom once in a blue moon mean?
English|S09|medium|What is the difference between its and it's?
English|S10|medium|What is a dangling modifier?
English|S11|medium|Change the sentence into passive voice: the committee approved the plan.
English|S12|medium|What is the difference between who and whom?
English|S13|medium|What does the word ambiguous mean?
English|S14|medium|What is the difference between affect and effect?
English|S15|medium|What is a metaphor and how is it different from a simile?
English|S16|hard|What is the difference between irony and sarcasm?
English|S17|hard|Identify the clause type in: although it rained, the match continued.
English|S18|hard|What is a split infinitive and is it wrong?
English|S19|hard|Explain the difference between denotation and connotation.
English|S20|hard|What is the rhetorical effect of anaphora?
Current Affairs|S01|easy|Which country hosted the 2024 summer Olympics?
Current Affairs|S02|easy|Who is the current Chief Justice of India?
Current Affairs|S03|easy|Which mission landed India's Chandrayaan-3 on the moon?
Current Affairs|S04|easy|How many countries are members of the G20?
Current Affairs|S05|easy|Which organisation publishes the Human Development Index?
Current Affairs|S06|easy|What does UPI stand for?
Current Affairs|S07|easy|Which city hosts the Indian Parliament?
Current Affairs|S08|easy|What is the full form of ISRO?
Current Affairs|S09|medium|What was the main outcome of the COP28 summit?
Current Affairs|S10|medium|What is the Digital Personal Data Protection Act about?
Current Affairs|S11|medium|What is the purpose of the National Green Hydrogen Mission?
Current Affairs|S12|medium|Which countries joined BRICS in 2024?
Current Affairs|S13|medium|What is India's rank in the latest Global Hunger Index?
Current Affairs|S14|medium|What does the Unified Pension Scheme change?
Current Affairs|S15|medium|What is the role of the Election Commission of India?
Current Affairs|S16|hard|How does the GST compensation cess work for states?
Current Affairs|S17|hard|What is the significance of the India-Middle East-Europe corridor?
Current Affairs|S18|hard|How does the Insolvency and Bankruptcy Code resolve stressed assets?
Current Affairs|S19|hard|What are the main sticking points in global climate finance talks?
Current Affairs|S20|hard|Why did India oppose a binding emission target at recent summits?
"""


def load():
    """Return the bank as a list of dicts."""
    rows = []
    for line in RAW.strip().splitlines():
        topic, setter, level, text = line.split("|", 3)
        rows.append({"topic": topic, "setter": setter, "level": level, "text": text.strip()})
    return rows
