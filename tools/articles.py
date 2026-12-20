"""Knowledge Hub content. Edit or add articles here, then run: python3 tools/build.py"""
D = "2026-12-20"
CATEGORIES = [
 {"slug":"science","name":"Science","icon":"🔬","blurb":"Clear explanations of biology, chemistry, physics and the natural world."},
 {"slug":"ict","name":"ICT","icon":"💻","blurb":"Computers, networks, digital safety and information technology basics."},
 {"slug":"mathematics","name":"Mathematics","icon":"➗","blurb":"Worked methods and examples for school mathematics."},
 {"slug":"english","name":"English Education","icon":"📖","blurb":"Grammar, writing and communication skills for students."},
 {"slug":"general-knowledge","name":"General Knowledge","icon":"🌏","blurb":"Geography, world facts and useful background knowledge."},
 {"slug":"technology-tutorials","name":"Technology Tutorials","icon":"🛠️","blurb":"Step-by-step guides to everyday software and web skills."},
 {"slug":"student-resources","name":"Student Learning Resources","icon":"🎓","blurb":"Study methods, planning tips and exam preparation advice."},
]
_A = [
dict(slug="how-photosynthesis-works",cat="science",title="How Photosynthesis Works: A Step-by-Step Guide",read=5,tags=["biology","plants","photosynthesis"],
 summary="Learn how plants turn light, water and carbon dioxide into food and oxygen, and why this process supports almost all life on Earth.",
 body="""<h2>What is photosynthesis?</h2><p>Photosynthesis is the process by which green plants, algae and some bacteria use light energy to make food. The food is a sugar called glucose, and oxygen is released as a by-product. Nearly every food chain begins with photosynthesis, and the oxygen it releases is the oxygen most living things breathe.</p>
<h2>The word and symbol equation</h2><p>In words: carbon dioxide + water, in the presence of light and chlorophyll, produces glucose + oxygen.</p><p><code>6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂</code></p>
<h2>Where it happens</h2><p>Photosynthesis takes place mainly in the leaves, inside tiny structures called <strong>chloroplasts</strong>. Chloroplasts contain <strong>chlorophyll</strong>, the green pigment that absorbs light, mostly red and blue wavelengths. Carbon dioxide enters through small pores called <strong>stomata</strong>, water travels up from the roots through the xylem, and the sugar produced is carried to other parts of the plant through the phloem.</p>
<h2>The two stages</h2><ol><li><strong>Light-dependent stage:</strong> chlorophyll absorbs light. This energy splits water molecules, releasing oxygen and storing energy in carrier molecules.</li><li><strong>Light-independent stage (Calvin cycle):</strong> the stored energy is used to build glucose from carbon dioxide.</li></ol>
<h2>What affects the rate?</h2><table><tr><th>Factor</th><th>Effect</th></tr><tr><td>Light intensity</td><td>Rate rises with more light until another factor becomes limiting</td></tr><tr><td>Carbon dioxide</td><td>More CO₂ increases the rate up to a limit</td></tr><tr><td>Temperature</td><td>Rises with warmth, but enzymes stop working if it is too hot</td></tr></table>
<h2>What plants do with the glucose</h2><p>Plants use glucose for respiration to release energy, convert it into starch for storage, build cellulose for cell walls, and make proteins and oils with the help of minerals from the soil.</p>
<div class="callout"><strong>Quick experiment:</strong> a leaf kept in the dark for a day, then exposed to light and tested with iodine solution, shows starch only in the parts that received light.</div>"""),
dict(slug="states-of-matter-explained",cat="science",title="States of Matter and Changes of State Explained",read=5,tags=["chemistry","physics","matter"],
 summary="Understand solids, liquids and gases using the particle model, and learn the names of the changes between them.",
 body="""<h2>Matter and particles</h2><p>Everything that has mass and takes up space is matter. The particle model says matter is made of tiny particles that are always in motion. The arrangement and movement of those particles decides whether a substance is a solid, a liquid or a gas.</p>
<h2>The three common states</h2><table><tr><th>State</th><th>Particles</th><th>Shape and volume</th></tr><tr><td>Solid</td><td>Closely packed, fixed positions, vibrate</td><td>Fixed shape, fixed volume</td></tr><tr><td>Liquid</td><td>Close together, can slide past each other</td><td>Takes the shape of its container, fixed volume</td></tr><tr><td>Gas</td><td>Far apart, move quickly in all directions</td><td>Fills its container, no fixed volume</td></tr></table>
<h2>Changes of state</h2><ul><li><strong>Melting:</strong> solid to liquid when heated.</li><li><strong>Freezing:</strong> liquid to solid when cooled.</li><li><strong>Evaporation and boiling:</strong> liquid to gas. Evaporation happens at the surface at any temperature; boiling happens throughout the liquid at the boiling point.</li><li><strong>Condensation:</strong> gas to liquid when cooled.</li><li><strong>Sublimation:</strong> solid straight to gas, for example dry ice (solid carbon dioxide).</li></ul>
<h2>What happens to the energy?</h2><p>Heating gives particles more energy, so they move faster and can overcome the forces holding them together. During a change of state the temperature stays constant even though heat is still being supplied, because the energy is used to separate particles rather than to raise temperature. For water, melting occurs at 0 °C and boiling at 100 °C at normal sea-level pressure.</p>
<h2>Everyday examples</h2><p>Wet clothes dry by evaporation, windows mist by condensation, and ice cream melts when it warms. Gases can be compressed because there is so much space between particles, while liquids and solids can hardly be compressed.</p>
<div class="callout"><strong>Check yourself:</strong> why does a puddle disappear on a sunny day even though the water never reaches 100 °C?</div>"""),
dict(slug="computer-hardware-and-software",cat="ict",title="What Is a Computer? Hardware, Software and How They Work Together",read=6,tags=["computers","hardware","software"],
 summary="A beginner-friendly guide to the parts of a computer, the difference between hardware and software, and the input-process-output cycle.",
 body="""<h2>The basic idea</h2><p>A computer is an electronic device that accepts data, processes it by following instructions, stores the result and presents it as useful information. This is often summarised as <strong>input, process, output and storage</strong>.</p>
<h2>Hardware: the physical parts</h2><ul><li><strong>Input devices:</strong> keyboard, mouse, scanner, microphone.</li><li><strong>Processor (CPU):</strong> carries out instructions. It is often called the brain of the computer.</li><li><strong>Memory (RAM):</strong> temporary working space. Its contents are lost when power is switched off.</li><li><strong>Storage:</strong> hard disks, solid-state drives and flash drives keep data permanently.</li><li><strong>Output devices:</strong> monitor, printer, speakers.</li></ul>
<h2>Software: the instructions</h2><p>Software is the set of programs that tells the hardware what to do. It cannot be touched.</p><table><tr><th>Type</th><th>Purpose</th><th>Examples</th></tr><tr><td>Operating system</td><td>Manages hardware and runs other programs</td><td>Windows, Android, Linux</td></tr><tr><td>Application software</td><td>Helps users do tasks</td><td>Word processor, spreadsheet, web browser</td></tr><tr><td>Utility software</td><td>Maintains the computer</td><td>Antivirus, backup tools</td></tr></table>
<h2>How they work together</h2><p>When you type a letter, the keyboard sends a signal to the processor. The operating system passes it to the word processor, which stores the text in RAM and shows it on the monitor. When you press Save, the data is copied from RAM to storage so that it is not lost.</p>
<h2>RAM versus storage</h2><p>Students often confuse these. RAM is fast and temporary, like a desk where you spread out the work you are doing now. Storage is slower but permanent, like a cupboard where you keep finished work.</p>
<div class="callout"><strong>Remember:</strong> a computer with excellent hardware is useless without software, and software cannot run without hardware.</div>"""),
dict(slug="strong-passwords-and-online-safety",cat="ict",title="How to Create Strong Passwords and Stay Safe Online",read=5,tags=["security","passwords","internet safety"],
 summary="Practical rules for building strong passwords, recognising phishing messages and protecting your accounts.",
 body="""<h2>Why passwords matter</h2><p>Your passwords protect school accounts, email and social media. If someone guesses or steals one, they can read your messages, pretend to be you, or damage your work.</p>
<h2>What makes a password strong</h2><ul><li><strong>Length:</strong> aim for at least 12 characters. Length matters more than complexity.</li><li><strong>Unpredictability:</strong> avoid names, birthdays, school names and simple patterns such as 123456.</li><li><strong>Uniqueness:</strong> use a different password for every important account, so one leak does not open them all.</li></ul>
<h2>A good method: the passphrase</h2><p>Join several random words into a sentence-like phrase that is easy for you to remember but hard for others to guess. Adding numbers or symbols in unexpected places makes it stronger still. A password manager can store many different passwords safely if you are comfortable using one.</p>
<h2>Turn on two-step verification</h2><p>Two-step verification asks for a second proof, such as a code sent to your phone, in addition to your password. Even if someone learns your password, they cannot easily get in.</p>
<h2>Recognising phishing</h2><p>Phishing messages pretend to come from a trusted organisation and try to make you click a link or share a password. Warning signs include urgent threats, spelling mistakes, an unusual sender address, and links that do not match the real website. If in doubt, do not click: open the website yourself by typing its address.</p>
<h2>Good habits</h2><ul><li>Never share your password, even with friends.</li><li>Log out of shared computers.</li><li>Keep software and apps updated.</li><li>Tell a teacher or parent if something online makes you uncomfortable.</li></ul>"""),
dict(slug="fractions-decimals-percentages",cat="mathematics",title="Understanding Fractions, Decimals and Percentages",read=6,tags=["fractions","decimals","percentages"],
 summary="See how fractions, decimals and percentages are three ways of writing the same number, and how to convert between them.",
 body="""<h2>Three forms, one value</h2><p>A fraction, a decimal and a percentage can describe exactly the same amount. For example, one half is ½, 0.5 and 50%.</p>
<h2>Fraction to decimal</h2><p>Divide the numerator (top) by the denominator (bottom). For <sup>3</sup>/<sub>4</sub>: 3 ÷ 4 = 0.75.</p>
<h2>Decimal to percentage</h2><p>Multiply by 100. So 0.75 × 100 = 75%. To go back, divide the percentage by 100.</p>
<h2>Fraction to percentage</h2><p>Convert to a decimal first, then multiply by 100. Alternatively, make the denominator 100: <sup>3</sup>/<sub>5</sub> = <sup>60</sup>/<sub>100</sub> = 60%.</p>
<h2>Common equivalents to memorise</h2><table><tr><th>Fraction</th><th>Decimal</th><th>Percentage</th></tr><tr><td>1/2</td><td>0.5</td><td>50%</td></tr><tr><td>1/4</td><td>0.25</td><td>25%</td></tr><tr><td>3/4</td><td>0.75</td><td>75%</td></tr><tr><td>1/5</td><td>0.2</td><td>20%</td></tr><tr><td>1/10</td><td>0.1</td><td>10%</td></tr></table>
<h2>Worked example: finding a percentage of an amount</h2><p>A book costs Rs. 800 and is discounted by 15%.</p><ol><li>Find 15% of 800: 15 ÷ 100 × 800 = 120.</li><li>Subtract the discount: 800 − 120 = Rs. 680.</li></ol>
<h2>Worked example: marks as a percentage</h2><p>If you score 36 out of 45, then 36 ÷ 45 = 0.8, which is 80%.</p>
<div class="callout"><strong>Tip:</strong> to compare numbers written in different forms, convert them all to decimals or percentages first.</div>"""),
dict(slug="solving-linear-equations",cat="mathematics",title="How to Solve Linear Equations Step by Step",read=5,tags=["algebra","equations"],
 summary="A clear method for solving one-variable equations by keeping both sides balanced, with worked examples and common mistakes.",
 body="""<h2>The balance idea</h2><p>An equation is like a balanced scale. Whatever you do to one side, you must do to the other. The goal is to get the unknown letter, usually x, alone on one side.</p>
<h2>Example 1: two steps</h2><p>Solve <code>3x + 5 = 20</code>.</p><ol><li>Subtract 5 from both sides: 3x = 15.</li><li>Divide both sides by 3: x = 5.</li><li>Check: 3(5) + 5 = 20 ✓.</li></ol>
<h2>Example 2: unknown on both sides</h2><p>Solve <code>5x − 7 = 2x + 8</code>.</p><ol><li>Subtract 2x from both sides: 3x − 7 = 8.</li><li>Add 7 to both sides: 3x = 15.</li><li>Divide by 3: x = 5.</li></ol>
<h2>Example 3: with brackets</h2><p>Solve <code>2(x + 4) = 18</code>.</p><ol><li>Expand: 2x + 8 = 18.</li><li>Subtract 8: 2x = 10.</li><li>Divide by 2: x = 5.</li></ol>
<h2>Common mistakes</h2><ul><li>Changing only one side of the equation.</li><li>Forgetting to multiply every term inside a bracket.</li><li>Sign errors when moving terms: moving a positive term across gives a negative one.</li></ul>
<h2>Always check your answer</h2><p>Substitute your solution back into the original equation. If both sides are equal, the answer is correct. This takes a few seconds and catches most errors.</p>
<div class="callout"><strong>Practice:</strong> solve 4x − 3 = 13, and 7 − 2x = 1. (Answers: x = 4 and x = 3.)</div>"""),
dict(slug="english-tenses-guide",cat="english",title="English Tenses: Simple Present, Past and Future",read=5,tags=["grammar","tenses"],
 summary="Learn when to use the simple present, simple past and simple future tenses, with clear examples and common errors.",
 body="""<h2>What is a tense?</h2><p>A tense shows when an action happens. The three simple tenses are the foundation of English grammar.</p>
<h2>Simple present</h2><p>Use it for habits, routines and general truths.</p><ul><li>She <em>walks</em> to school every day.</li><li>Water <em>boils</em> at 100 °C.</li></ul><p>With he, she and it, add -s or -es to the verb: he plays, she watches.</p>
<h2>Simple past</h2><p>Use it for finished actions. Regular verbs add -ed; irregular verbs change form.</p><ul><li>We <em>visited</em> Kandy last year.</li><li>He <em>ate</em> his lunch quickly. (eat → ate)</li></ul>
<h2>Simple future</h2><p>Use <em>will</em> + base verb for predictions, promises and decisions made now.</p><ul><li>It <em>will rain</em> tomorrow.</li><li>I <em>will help</em> you.</li></ul>
<h2>Questions and negatives</h2><table><tr><th>Tense</th><th>Negative</th><th>Question</th></tr><tr><td>Present</td><td>She does not walk.</td><td>Does she walk?</td></tr><tr><td>Past</td><td>She did not walk.</td><td>Did she walk?</td></tr><tr><td>Future</td><td>She will not walk.</td><td>Will she walk?</td></tr></table>
<h2>Common errors</h2><ul><li>"He go to school" → He <em>goes</em> to school.</li><li>"I didn't went" → I didn't <em>go</em> (after did, use the base verb).</li><li>Mixing tenses in one sentence without a reason.</li></ul>
<div class="callout"><strong>Practice:</strong> rewrite "Nimal plays cricket" in the past and the future.</div>"""),
dict(slug="how-to-write-a-clear-paragraph",cat="english",title="How to Write a Clear Paragraph",read=5,tags=["writing","paragraphs","composition"],
 summary="A simple structure for writing strong paragraphs: topic sentence, supporting details and a concluding sentence.",
 body="""<h2>One paragraph, one idea</h2><p>A good paragraph focuses on a single main idea. When you start a new idea, start a new paragraph. This helps the reader follow your thinking.</p>
<h2>The structure</h2><ol><li><strong>Topic sentence:</strong> states the main idea.</li><li><strong>Supporting sentences:</strong> give reasons, examples or facts.</li><li><strong>Concluding sentence:</strong> closes the idea or links to the next one.</li></ol>
<h2>A model paragraph</h2><blockquote>Reading every day improves a student's English. First, it introduces new words in context, so their meaning is easier to remember. Second, it shows how good sentences are built. For example, a short story can teach how writers use time words such as "later" or "meanwhile". Therefore, even fifteen minutes of reading daily can make writing stronger.</blockquote>
<h2>Linking words</h2><p>Connectives guide the reader: <em>first, next, however, for example, because, therefore, finally</em>. Use them where they help, but do not stuff every sentence with them.</p>
<h2>Editing checklist</h2><ul><li>Does every sentence relate to the topic sentence?</li><li>Are sentences varied in length?</li><li>Have you checked spelling, capital letters and full stops?</li><li>Did you read it aloud to catch awkward phrases?</li></ul>
<h2>Common problems</h2><p>Long paragraphs with several ideas, repeating the same word, and writing sentences that are only loosely connected are the most frequent weaknesses. Plan in one line before you write: <em>what is my one idea, and what are two details that prove it?</em></p>"""),
dict(slug="sri-lanka-geography-basics",cat="general-knowledge",title="Sri Lanka at a Glance: Geography Basics",read=5,tags=["Sri Lanka","geography"],
 summary="Key geographical facts about Sri Lanka, including its location, climate zones, major rivers and administrative divisions.",
 body="""<h2>Location</h2><p>Sri Lanka is an island nation in the Indian Ocean, lying south-east of India and separated from it by the Palk Strait. Its position near the equator gives it a warm tropical climate all year.</p>
<h2>Capitals</h2><p>The legislative capital is Sri Jayawardenepura Kotte, while Colombo is the largest city and commercial centre.</p>
<h2>Landforms</h2><ul><li>The central highlands contain the island's highest mountains. Pidurutalagala (Mount Pedro) is the highest, at about 2,524 metres.</li><li>Coastal plains surround the highlands, especially in the north, east and south.</li><li>The Mahaweli is the longest river, flowing from the central hills to the Bay of Bengal near Trincomalee.</li></ul>
<h2>Climate and monsoons</h2><p>The island has two main monsoon seasons. The south-west monsoon brings rain mainly to the south-western part of the island, which is the Wet Zone. The north-east monsoon affects the north and east. The drier parts of the island form the Dry Zone, with the Intermediate Zone between.</p>
<h2>Administration</h2><p>Sri Lanka is divided into nine provinces and twenty-five districts. Welimada is a town in the Badulla District of the Uva Province.</p>
<h2>Why geography matters</h2><p>Climate and landforms shape agriculture. Tea grows in the cool, wet central highlands, rice in many lowland areas, and coconut in the coastal belt. Understanding location helps explain trade, settlement and weather patterns.</p>
<div class="callout"><strong>Study tip:</strong> draw a blank map and label the provinces, the main rivers and the highest mountain from memory.</div>"""),
dict(slug="continents-and-oceans",cat="general-knowledge",title="The Seven Continents and Five Oceans",read=4,tags=["world geography","continents","oceans"],
 summary="A quick reference to the world's continents and oceans, with size comparisons and memory tips.",
 body="""<h2>The seven continents</h2><p>From largest to smallest by area: Asia, Africa, North America, South America, Antarctica, Europe and Australia (Oceania). Asia is both the largest and the most populous continent, and Sri Lanka is part of Asia.</p>
<h2>The five oceans</h2><table><tr><th>Ocean</th><th>Notes</th></tr><tr><td>Pacific</td><td>Largest and deepest ocean</td></tr><tr><td>Atlantic</td><td>Second largest, lies between the Americas and Europe/Africa</td></tr><tr><td>Indian</td><td>Third largest, surrounds Sri Lanka</td></tr><tr><td>Southern</td><td>Surrounds Antarctica</td></tr><tr><td>Arctic</td><td>Smallest and shallowest, around the North Pole</td></tr></table>
<h2>Where is the equator?</h2><p>The equator is an imaginary line at 0° latitude that divides Earth into the Northern and Southern Hemispheres. Sri Lanka lies a little north of it, between about 6° and 10° north.</p>
<h2>Latitude and longitude</h2><p>Latitude measures distance north or south of the equator. Longitude measures distance east or west of the Prime Meridian, which passes through Greenwich, London. Together they give the exact position of any place.</p>
<h2>Memory tips</h2><ul><li>Make a sentence from the first letters of the continents.</li><li>Remember that Africa, Asia and Europe share one large landmass, Afro-Eurasia, but are counted as three continents.</li><li>Trace the oceans on a map while saying their names aloud.</li></ul>
<h2>Test yourself</h2><p>Name the ocean to the south of Sri Lanka. Which continent has no permanent population? (Indian Ocean; Antarctica has only research staff.)</p>"""),
dict(slug="spreadsheet-formulas-for-beginners",cat="technology-tutorials",title="Spreadsheet Formulas for Beginners: SUM, AVERAGE and IF",read=6,tags=["spreadsheets","excel","formulas"],
 summary="A practical tutorial on writing your first spreadsheet formulas to total, average and make decisions with data.",
 body="""<h2>Cells, rows and columns</h2><p>A spreadsheet is a grid. Columns are letters (A, B, C), rows are numbers (1, 2, 3), and each box is a cell with an address such as B3. Formulas always begin with an equals sign.</p>
<h2>Your first formula</h2><p>Type numbers in cells A1 and A2, then in A3 type <code>=A1+A2</code> and press Enter. The result updates automatically if you change A1 or A2, which is the real power of spreadsheets.</p>
<h2>SUM</h2><p><code>=SUM(B2:B6)</code> adds all values from B2 to B6. The colon means "from … to".</p>
<h2>AVERAGE</h2><p><code>=AVERAGE(B2:B6)</code> gives the mean of the same range. To find the highest and lowest values use <code>=MAX(B2:B6)</code> and <code>=MIN(B2:B6)</code>.</p>
<h2>IF: making decisions</h2><p>Suppose marks are in B2 and the pass mark is 40. Use:</p><pre><code>=IF(B2&gt;=40,"Pass","Fail")</code></pre><p>The formula tests the condition, then returns the first text if true and the second if false.</p>
<h2>Copying formulas</h2><p>Drag the small square at the corner of a cell to copy a formula down a column. References adjust automatically: B2 becomes B3, B4 and so on. To stop a reference changing, lock it with dollar signs, for example <code>$B$1</code>.</p>
<h2>Common errors</h2><table><tr><th>Message</th><th>Meaning</th></tr><tr><td>#DIV/0!</td><td>Division by zero or an empty cell</td></tr><tr><td>#NAME?</td><td>Misspelled function name</td></tr><tr><td>#VALUE!</td><td>Text used where a number is needed</td></tr></table>
<div class="callout"><strong>Privacy note:</strong> practise with sample data, not real student records.</div>"""),
dict(slug="build-your-first-web-page",cat="technology-tutorials",title="Build Your First Web Page with HTML",read=7,tags=["HTML","web design","coding"],
 summary="A beginner tutorial that explains HTML tags and builds a simple web page you can open in any browser.",
 body="""<h2>What is HTML?</h2><p>HTML (HyperText Markup Language) describes the structure of a web page using tags. Browsers read the tags and display headings, paragraphs, links and images.</p>
<h2>Step 1: create the file</h2><p>Open a plain text editor such as Notepad. Type the code below and save the file as <code>index.html</code>, choosing "All files" so that it is not saved as .txt.</p>
<pre><code>&lt;!DOCTYPE html&gt;
&lt;html lang="en"&gt;
&lt;head&gt;
  &lt;meta charset="utf-8"&gt;
  &lt;title&gt;My First Page&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
  &lt;h1&gt;Hello, world!&lt;/h1&gt;
  &lt;p&gt;This is my first web page.&lt;/p&gt;
&lt;/body&gt;
&lt;/html&gt;</code></pre>
<h2>Step 2: open it</h2><p>Double-click the file. It opens in your browser. Edit the text, save, and refresh to see changes.</p>
<h2>Step 3: learn the main tags</h2><table><tr><th>Tag</th><th>Use</th></tr><tr><td><code>&lt;h1&gt;</code> to <code>&lt;h6&gt;</code></td><td>Headings, h1 is the most important</td></tr><tr><td><code>&lt;p&gt;</code></td><td>Paragraph</td></tr><tr><td><code>&lt;a href="…"&gt;</code></td><td>Link</td></tr><tr><td><code>&lt;img src="…" alt="…"&gt;</code></td><td>Image with description</td></tr><tr><td><code>&lt;ul&gt;</code> and <code>&lt;li&gt;</code></td><td>Bulleted list</td></tr></table>
<h2>Step 4: add a link and an image</h2><pre><code>&lt;a href="https://example.com"&gt;Visit a website&lt;/a&gt;
&lt;img src="photo.jpg" alt="Our school garden"&gt;</code></pre><p>Always write an <code>alt</code> description so that screen-reader users and slow connections still understand the image.</p>
<h2>Step 5: style it with CSS</h2><p>Add inside the head: <code>&lt;style&gt; body{font-family:sans-serif;margin:2rem;} h1{color:#0b4f9c;} &lt;/style&gt;</code>. CSS controls colours, fonts and layout.</p>
<h2>Next steps</h2><p>Make a page about your class or hobby, then learn CSS layout and a little JavaScript.</p>"""),
dict(slug="active-recall-and-spaced-repetition",cat="student-resources",title="Study Smarter: Active Recall and Spaced Repetition",read=5,tags=["study skills","revision","memory"],
 summary="Two research-backed techniques that help students remember more with less time, and how to start using them this week.",
 body="""<h2>Why rereading is not enough</h2><p>Many students reread notes or highlight text. This feels productive but often gives only a feeling of familiarity. To remember something, you need to practise retrieving it from memory.</p>
<h2>Active recall</h2><p>Active recall means testing yourself instead of just reviewing. Close the book and try to answer from memory.</p><ul><li>Turn headings in your notes into questions and answer them.</li><li>Make flashcards with a question on one side and the answer on the other.</li><li>Explain a topic aloud as if teaching a friend.</li><li>Do past paper questions without looking at the answers first.</li></ul>
<h2>Spaced repetition</h2><p>Spacing means reviewing material at increasing intervals instead of cramming once. A simple schedule is: review a topic the day after learning it, then after three days, then after a week, then after two weeks.</p>
<h2>Putting them together</h2><ol><li>Learn a topic in class or from your textbook.</li><li>Tonight, write three questions about it and answer them tomorrow without notes.</li><li>Mark the ones you missed and review those again in three days.</li><li>Keep a small box or notebook of questions to revisit each week.</li></ol>
<h2>Other helpful habits</h2><ul><li>Study in short sessions of about 25 to 40 minutes with short breaks.</li><li>Mix topics or subjects within a week instead of finishing one at a time.</li><li>Sleep well, because sleep helps memory.</li></ul>
<div class="callout"><strong>Try this week:</strong> pick one subject, create ten flashcards, and test yourself on three different days.</div>"""),
dict(slug="exam-revision-timetable",cat="student-resources",title="How to Plan an Exam Revision Timetable",read=5,tags=["exams","planning","time management"],
 summary="Build a realistic revision timetable in five steps, with a sample weekly plan and tips for staying on track.",
 body="""<h2>Why a plan helps</h2><p>A timetable turns a big, stressful task into small daily jobs. It also makes sure that every subject gets attention, not only the ones you enjoy.</p>
<h2>Step 1: list exam dates and topics</h2><p>Write down every exam, its date and the topics you must cover. Ask your teacher for the syllabus if you are unsure.</p>
<h2>Step 2: rate your confidence</h2><p>Mark each topic as strong, medium or weak. Give weak topics the most time, but keep revisiting strong ones briefly.</p>
<h2>Step 3: count your available hours</h2><p>Be realistic. Subtract school, tuition, meals, travel, chores and rest. A plan with too many hours fails by the third day.</p>
<h2>Step 4: fill the timetable</h2><table><tr><th>Time</th><th>Activity</th></tr><tr><td>4:00 – 4:45</td><td>Subject A: weak topic, active recall</td></tr><tr><td>4:45 – 5:00</td><td>Break and water</td></tr><tr><td>5:00 – 5:45</td><td>Subject B: past paper questions</td></tr><tr><td>7:30 – 8:00</td><td>Quick review of the day's notes</td></tr></table><p>Leave one half-day free each week for catching up.</p>
<h2>Step 5: review weekly</h2><p>Every Sunday, tick off what you completed and adjust the next week. Missing a session is normal; move it rather than abandoning the plan.</p>
<h2>Tips for exam week</h2><ul><li>Prepare stationery and your admission details the night before.</li><li>Revise summaries and formulae, not new material.</li><li>Eat properly and sleep, as tired minds forget more.</li></ul>
<div class="callout"><strong>Remember:</strong> a simple plan you follow is better than a perfect plan you ignore.</div>"""),
]
# interleave by category so the newest / home-page articles are varied
_by = {c["slug"]: [a for a in _A if a["cat"] == c["slug"]] for c in CATEGORIES}
ARTICLES = []
for i in range(2):
    for c in CATEGORIES: ARTICLES.append(dict(_by[c["slug"]][i], date=D))
