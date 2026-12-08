from model import local_model
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

prompt1 = PromptTemplate(
    template='Generate short and simple notes from the following text {text}',
    input_variables=['text']
)

prompt2 = PromptTemplate(
    template='Generate 5 short question answer from the following text {text}',
    input_variables=['text']
)

prompt3 = PromptTemplate(
    template='merge the provided notes and quiz into a single document \n notes -> {notes} and \n quiz -> {quiz}',
    input_variables=['notes', 'quiz']
)

parser = StrOutputParser()

parallel_chain = RunnableParallel(
    {
        'notes' : prompt1 | local_model | parser,
        'quiz' : prompt2 | local_model | parser
    }
)

merge_chain = prompt3 | local_model | parser

chain = parallel_chain | merge_chain

text = """
Contents hide
(Top)
Name

Dark
Page semi-protected
From Wikipedia, the free encyclopedia
This article is about the media franchise. For the eponymous fictional creatures, see List of Pokémon. For other uses, see Pokémon (disambiguation).

Another article has been nominated for merging into this article.
It has been suggested that Pokémon and pornography be merged into this article. You are welcome to participate in the merge discussion to help us reach consensus.
Pokémon

International franchise logo
Created by	Satoshi Tajiri
Original work	Pocket Monsters Red and Pocket Monsters Green (1996)
Owner	The Pokémon Company[a]
Years	1996–present
Print publications
Comics	See list of Pokémon manga
Films and television
Films	See list of Pokémon films
Animated series	Pokémon (1997–present)
Games
Traditional	Pokémon Trading Card Game
Video game	Pokémon video game series
Official website
Official hub
Pokémon[b][c] is a Japanese media franchise consisting of video games, animated series and films, a trading card game, and other related media. The franchise takes place in a shared universe in which humans co-exist with the eponymous creatures, a large variety of species endowed with special powers. The franchise's primary target audience is children aged 5 to 12,[4] but it is known to attract people of all ages.[I] Pokémon is estimated to be the world's highest-grossing media franchise, including Pokémon media among the best-selling video games and trading card games.

The franchise originated as a pair of role-playing games developed by Game Freak, from an original concept by its founder, Satoshi Tajiri. Released on the Game Boy on 27 February 1996, the games became sleeper hits and were followed by manga series, a trading card game, and anime series and films. From 1998 to 2000, Pokémon was exported to the rest of the world, creating an unprecedented global phenomenon dubbed "Pokémania". By 2002, the craze had ended, after which Pokémon became a fixture in popular culture, with new products releasing to this day. In 2016, the franchise spawned a second craze with the release of the AR game Pokémon Go, developed by Niantic.

The franchise is managed by the Pokémon Company (TPC), which was established in 2000[d] by the joint owners of the franchise: original video game series publisher Nintendo, Trading Card Game developer Creatures, and Game Freak.[1] The three companies also own the anime series alongside TV Tokyo, ShoPro, and JR Kikaku,[2] and Pikachu Project, a joint venture between The Pokémon Company, TV Tokyo, and ShoPro, owns the anime films.[3] Since 2009, The Pokémon Company International (TPCi), a subsidiary of TPC, has managed the franchise in all regions outside Asia.[14][15]

Name
The full name of the franchise is Pocket Monsters (ポケットモンスター, Poketto Monsutā), which has been commonly abbreviated to Pokemon (ポケモン) since its launch. When the franchise was released internationally, the short form of the title was used, with an acute accent (´) over the e to aid in pronunciation.[16]
Yellow § Development

Two original Game Boys
Two media channels that would play important roles in the Pokémon franchise were the CoroCoro Comic, released monthly, and its sister magazine Bessatsu CoroCoro Comic, released bi-monthly. Both manga magazines are published by Shogakukan, a long-time business partner of Nintendo, and have featured manga based on Nintendo properties (e.g. Super Mario-kun, Kirby of the Stars, Donkey Kong). At the time of Pokémon's release, the main CoroCoro magazine was read by one in four elementary school students.[113] CoroCoro's deputy editor-in-chief was Masakazu Kubo [ja]. On Ishihara's suggestion,[114] Kubo commissioned the creation of a manga adaptation, written and illustrated by Kosaku Anakubo [ja].[115] Shogakukan, which frequently surveys their target groups, determined that the Pocket Monsters manga was well received.[116]

To further promote Red and Green, the May issue of CoroCoro, released on 15 April 1996, announced the "Legendary Pokémon Offer", centered around a mysterious, secret Pokémon called Mew.[117][118] Mew was a last-minute addition to Red and Green. It is unobtainable in the game(s) through usual means, and was intended to be used at a later point in some post-launch activity.[119] To participate in the promotion, CoroCoro readers had to send in a postcard, and from the entrants, 20 were selected at random. The winners then had to send in their cartridge so that Mew could be uploaded onto it. The lottery was a success and increased word-of-mouth.[33][119] By September, sales of Red and Green had surpassed 1 million units.[120]
 brought up the issue of whether the Pokémon in the anime could talk, and if not, how they could communicate. In the video games, each has a specific cry. In Anakubo's CoroCoro manga, most could speak. At first, the council believed there should be a mixture of Pokémon that could talk and some that could not. This idea was eventually discarded: the Pokémon had to make a specific cry. The council agreed that Pokémon were like animals, and while they and humans should be able to understand each other in the series, they should not speak each other's language.[165] It was decided that Pikachu would repeatedly say its own name in various intonations. The role of Pikachu was given to Ikue Otani. During try-outs, Yuyama had Otani voice Pikachu in normal Japanese, as well as in 'Pikachu talk', in which it only said the syllables of its name. Yuyama realized that, even in the latter style of limited communication, Otani was experienced enough to still convey the messages and emotions needed.[166]


Limited-edition Pokémon-themed donuts from Mister Donut, Kaohsiung
Pocket Monsters premiered on 1 A
Possibly the first official to show interest in a North American launch of Pokémon was Minoru Arakawa, founder and then-president of Nintendo of America (NoA). Arakawa visited Japan to participate in Shoshinkai 1996, held 22–24 November. It was around this time when he first played one of the three Pokémon titles released at the time. He thought the games were promising, but Nintendo in Japan (NCL) had no plans at the time to release them elsewhere. He returned to America with a few cartridges and tested the game on his employees – they did not believe it would work in the US.[189] At the time, role-playing games (RPGs) were not very popular outside Japan,[190] and NoA executives believed that American children did not have the attention span for such a complex title.[191] Americans were said to be more interested in sport- and action-oriented games, preferably with realistic graphics.[17][192] Japanese people, by contrast, were alleged to care more about characters and plot.[193] Up to that point, few Japanese properties had been successfully mainstreamed in the US, and if they were, it was alleged to be on account of having been properly Americanized: Mighty Morphin Power Rangers was considered a prime example of this.[194] Visually, Pokémon was believed to be too kawaii, or cute. It was assumed that Pokémon could not succeed on cute alone – it must also be cool.[195][196] In an effort to enhance the franchise's coolness, NoA considered a graphical redesign and contracted a few external artists to create some test-designs for the American market.[191][196] The mockups they proposed included 'graffiti style' drawings,[196] 'beefed-up' and more muscular-looking Pokémon,[197] and a new Pikachu that looked like "a tiger with huge breasts".[195] Arakawa concluded that it "didn't work",[196] and by that time, the anime had begun its production in Japan, leading NoA to conclude it was too late for a graphical revamp anyway.[191]

Of pivotal importance to Pokémon's global expansion was Alfred R. Kahn, CEO of US-based 4Kids Entertainment, NoA's licensing agent since 1987.[198][199] Convinced of the franchise's potential, Kahn agreed to invest an undisclosed sum in return for both the anime and licensing rights.[190] Pokémon became one of the first Japanese media franchises in which both the localization of the anime and the licensing of merchandise were handled by a single company, as well as a non

"""

result = chain.invoke({'text' : text})
print(result)