#!/usr/bin/env python3
"""Build 'Naruto Clan's & All Their Info' repo: folder + PDF per clan."""
import os, json
from fpdf import FPDF

ROOT = os.path.dirname(os.path.abspath(__file__))

CLANS = {
"Uzumaki": ("Uzushiogakure (Land of Whirlpools), allied with Konohagakure",
 "Fuinjutsu (sealing techniques), enormous chakra reserves, strong life force and longevity, red hair. Ideal jinchuriki hosts.",
 ["Ashina Uzumaki (clan leader)","Mito Uzumaki (Hashirama's wife, first Nine-Tails jinchuriki)",
  "Kushina Uzumaki (Naruto's mother, second jinchuriki, Adamantine Sealing Chains)",
  "Naruto Uzumaki (Seventh Hokage, third jinchuriki)","Nagato (Pain, Rinnegan vessel)",
  "Fuso (Nagato's mother)","Karin (sensor/healer, awakened sealing chains)",
  "Boruto Uzumaki","Himawari Uzumaki (Kurama reincarnated in her)"],
 "Descended from Asura Otsutsuki's line, distant relatives of the Senju. Their village Uzushiogakure was destroyed by multiple nations who feared their sealing jutsu; survivors scattered and hid their identity. Konoha wears the Uzumaki spiral crest on its flak jackets in honor of the alliance. Techniques include Adamantine Sealing Chains, Reaper Death Seal, Eight Trigrams Seal, and the mask shrine outside Konoha."),
"Senju": ("Konohagakure (founders)",
 "Clan of a thousand skills: mastery of ninjutsu, taijutsu, genjutsu. Wood Release in Hashirama. Strong bodies and chakra from Asura's line.",
 ["Hashirama Senju (First Hokage, God of Shinobi)","Tobirama Senju (Second Hokage, creator of Shadow Clone, Flying Raijin, Edo Tensei)",
  "Tsunade (Fifth Hokage, one-quarter Uzumaki)","Nawaki (Tsunade's brother)","Butsuma Senju","Itama Senju","Kawarama Senju"],
 "Descended from Asura Otsutsuki. Fought the Uchiha for generations in the Warring States period until Hashirama and Madara founded Konohagakure. The clan effectively merged into the village; its name faded as members married into Konoha generally."),
"Uchiha": ("Konohagakure (co-founders)",
 "Sharingan and Mangekyo Sharingan, fire release, genjutsu. Curse of Hatred: strong emotions awaken greater power at great cost.",
 ["Indra Otsutsuki (ancestor)","Madara Uchiha","Izuna Uchiha","Obito Uchiha","Shisui Uchiha (Kotoamatsukami)",
  "Itachi Uchiha","Sasuke Uchiha","Fugaku Uchiha","Mikoto Uchiha","Sarada Uchiha","Kagami Uchiha","Hikaku Uchiha"],
 "Descended from Indra Otsutsuki. Co-founded Konoha with the Senju but were marginalized after Madara's defection, moved to the village outskirts as the Police Force, planned a coup, and were massacred by Itachi under Danzo's orders, sparing only Sasuke. Sasuke and Sarada carry the clan now."),
"Hyuga": ("Konohagakure",
 "Byakugan (near-360 vision, chakra network sight), Gentle Fist taijutsu that damages internal organs and chakra points. Main house / branch house system with the Caged Bird Seal.",
 ["Hiashi Hyuga","Hizashi Hyuga","Hinata Hyuga","Hanabi Hyuga","Neji Hyuga","Himawari Uzumaki (half Hyuga)","Boruto Uzumaki (half Hyuga)"],
 "Descended from Hamura Otsutsuki, brother of the Sage. One of Konoha's oldest and noblest clans. The branch house seal protected the Byakugan but bred resentment, embodied by Neji until Naruto changed his view of fate. Hinata and Naruto's marriage united Hyuga with Uzumaki."),
"Nara": ("Konohagakure",
 "Shadow manipulation jutsu (Shadow Possession, Shadow Stitching), genius-level intellect, medicine and deer antler remedies.",
 ["Shikaku Nara","Shikamaru Nara (Naruto's advisor)","Shikadai Nara","Yoshino Nara","Ensui Nara"],
 "Part of the Ino-Shika-Cho trio with Yamanaka and Akimichi for generations. Keepers of a forest of deer and a medical encyclopedia. Lazy by reputation, unmatched strategists."),
"Akimichi": ("Konohagakure",
 "Body expansion jutsu, calorie-to-chakra conversion, Butterfly Mode. Food pills that burn life force for power.",
 ["Choza Akimichi","Choji Akimichi","Chocho Akimichi","Torifu Akimichi"],
 "Ino-Shika-Cho trio member. Their strength grows with their size; Choji's Butterfly Mode converts fat to chakra wings. Kind-hearted clan that values food and friendship."),
"Yamanaka": ("Konohagakure",
 "Mind transfer and mind reading, sensory abilities, flower shop owners. Interrogation specialists.",
 ["Inoichi Yamanaka","Ino Yamanaka","Inojin Yamanaka","Santa Yamanaka"],
 "Ino-Shika-Cho trio member. Inoichi led Konoha's intelligence division and died in the Fourth War. Their jutsu link minds across battlefields."),
"Inuzuka": ("Konohagakure",
 "Fighting alongside ninken (ninja dogs), enhanced smell, Fang Over Fang. Feral taijutsu.",
 ["Tsume Inuzuka","Kiba Inuzuka and Akamaru","Hana Inuzuka","Kuromaru"],
 "A clan bonded to dogs from childhood; each member raises a ninken partner. Their sense of smell rivals ninja hounds."),
"Aburame": ("Konohagakure",
 "Insect hosts: kikaichu beetles live inside their bodies, feeding on chakra, used for tracking, draining, and defense. Nano-sized venomous rinkaichu in some members.",
 ["Shibi Aburame","Shino Aburame","Torune Aburame"],
 "Quiet, logical clan. Members give their bodies as hives in exchange for the insects' power. Shino became an Academy teacher."),
"Sarutobi": ("Konohagakure",
 "Fire release mastery, broad jutsu knowledge. Will of Fire philosophy.",
 ["Sasuke Sarutobi (legendary)","Hiruzen Sarutobi (Third Hokage, the Professor)","Asuma Sarutobi","Konohamaru Sarutobi","Mirai Sarutobi"],
 "Produced the Third Hokage. Asuma was one of the Twelve Guardian Ninja; Konohamaru idolizes Naruto and aims to be Hokage."),
"Hatake": ("Konohagakure",
 "White Chakra Sabre, prodigy shinobi. Small clan.",
 ["Sakumo Hatake (White Fang)","Kakashi Hatake (Sixth Hokage, Copy Ninja)"],
 "Sakumo was revered above the Sannin until a failed mission and disgrace led to his suicide. Kakashi inherited Obito's Sharingan and became Sixth Hokage."),
"Otsutsuki": ("Other dimensions / the moon",
 "Celestial clan that harvests chakra fruit from worlds via God Trees. Byakugan, Rinnegan, Karma, space-time jutsu. Near-godlike power.",
 ["Kaguya Otsutsuki","Hagoromo Otsutsuki (Sage of Six Paths)","Hamura Otsutsuki","Indra","Asura",
  "Toneri Otsutsuki","Momoshiki Otsutsuki","Kinshiki Otsutsuki","Isshiki Otsutsuki","Urashiki Otsutsuki (anime)"],
 "The origin of chakra on Earth: Kaguya ate the chakra fruit, her sons sealed her, and Hagoromo spread ninshu. Their descendants became the Senju, Uchiha, Uzumaki, and Hyuga. The main clan still sends harvesters to Earth in Boruto."),
"Kaguya": ("Land of Water (extinct)",
 "Shikotsumyaku: manipulating their own bones as weapons and armor. Battle-loving, feared.",
 ["Kimimaro (last member)"],
 "A bloodthirsty clan that attacked Kirigakure and was wiped out. Kimimaro, Orochimaru's vessel candidate, was the sole survivor and died fighting Gaara and Rock Lee."),
"Hozuki": ("Kirigakure",
 "Hydrification: turning their bodies to water. Swordsmanship (Seven Ninja Swordsmen).",
 ["Gengetsu Hozuki (Second Mizukage)","Mangetsu Hozuki","Suigetsu Hozuki"],
 "Gengetsu died mutually killing the Second Tsuchikage Mu. Mangetsu mastered all seven swords. Suigetsu traveled with Sasuke's Taka."),
"Yuki": ("Land of Water (persecuted)",
 "Ice Release: combining water and wind to create ice mirrors and weapons.",
 ["Haku","Haku's mother"],
 "Bloodline clans were hunted in the Land of Water after the civil wars; Haku's father killed his mother and tried to kill him. Zabuza took him in as a tool."),
"Chinoike": ("Land of Lightning / Valley of Hell",
 "Ketsuryugan: blood-red eyes controlling blood and iron-rich liquid, genjutsu.",
 ["Chino","En Oyashiro (collector, not clan)"],
 "Exiled to the Valley of Hell after a conflict with the Uchiha and Lightning daimyo politics. Featured in Sasuke Shinden."),
"Fuma": ("Land of Sound / Land of Fire (two branches)",
 "Shurikenjutsu; the Fuma shuriken. One branch served Orochimaru.",
 ["Arashi Fuma","Sasame Fuma","Kotaro Fuma"],
 "A famed ninja clan that declined; the Sound branch was manipulated by Orochimaru in filler arcs."),
"Shimura": ("Konohagakure",
 "Wind release; political influence through Root.",
 ["Danzo Shimura"],
 "Danzo founded Root, stole Sharingan and Hashirama cells, ordered the Uchiha massacre, and died fighting Sasuke. The clan is otherwise obscure."),
"Namikaze": ("Konohagakure",
 "No known bloodline; produced the Yellow Flash.",
 ["Minato Namikaze (Fourth Hokage)"],
 "Only Minato is known. His genius with Flying Raijin and Rasengan came from talent and Uzumaki sealing knowledge via Kushina, not a kekkei genkai."),
"Hagoromo": ("Warring States period",
 "Allied with Uchiha against Senju.",
 ["Unknown members"],
 "A clan from the Warring States era mentioned as Uchiha allies; little else is known."),
"Kamizuru": ("Iwagakure",
 "Bee and wasp manipulation, rival to Aburame.",
 ["First Tsuchikage's clan (anime/filler expanded)"],
 "Iwagakure's insect clan, humiliated by the Aburame in past wars."),
"Lee": ("Konohagakure",
 "Taijutsu specialists; some members cannot use ninjutsu/genjutsu.",
 ["Rock Lee","Metal Lee"],
 "Rock Lee proved a ninja with only taijutsu could stand with geniuses, opening the Eight Gates."),
"Haruno": ("Konohagakure",
 "No bloodline; produced a Sannin-level medic.",
 ["Sakura Haruno","Kizashi Haruno","Mebuki Haruno","Sarada Uchiha (daughter)"],
 "Ordinary civilian-turned-ninja family; Sakura's chakra control and medical ninjutsu under Tsunade made her legendary."),
}

def pdf_for(name, village, specialty, members, history):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 22)
    pdf.set_x(pdf.l_margin); pdf.multi_cell(0, 10, f"{name} Clan")
    pdf.set_font("Helvetica", "I", 12)
    pdf.set_x(pdf.l_margin); pdf.multi_cell(0, 8, village)
    pdf.ln(4)
    for title, body in [("Specialty / Kekkei Genkai", specialty),
                        ("Known Members", "\n".join(f"- {m}" for m in members)),
                        ("History", history),
                        ("Appearances Index",
                         "Frame-by-frame extraction is not included: it would require "
                         "copyrighted episode frames. This folder instead tracks "
                         "member appearance notes in appearances.md, to be filled "
                         "with episode/chapter references.")]:
        pdf.set_font("Helvetica", "B", 14)
        pdf.set_x(pdf.l_margin); pdf.multi_cell(0, 8, title)
        pdf.set_font("Helvetica", "", 11)
        pdf.set_x(pdf.l_margin); pdf.multi_cell(0, 6, body)
        pdf.ln(3)
    out = os.path.join(ROOT, name, f"{name}-Clan.pdf")
    pdf.output(out)
    return out

os.makedirs(ROOT, exist_ok=True)
index = []
for name, (village, specialty, members, history) in CLANS.items():
    folder = os.path.join(ROOT, name)
    os.makedirs(os.path.join(folder, "members"), exist_ok=True)
    pdf_for(name, village, specialty, members, history)
    with open(os.path.join(folder, "README.md"), "w") as f:
        f.write(f"# {name} Clan\n\n**Village:** {village}\n\n**Specialty:** {specialty}\n\n"
                f"**Known members:**\n" + "\n".join(f"- {m}" for m in members) +
                f"\n\n## History\n\n{history}\n\nFull write-up: `{name}-Clan.pdf`\n")
    with open(os.path.join(folder, "appearances.md"), "w") as f:
        f.write(f"# {name} Clan - Appearances Index\n\n"
                "Episode/chapter appearance references per member go here.\n"
                "Copyrighted frames are not stored in this repo.\n\n" +
                "\n".join(f"## {m}\n- TODO: episode/chapter list\n" for m in members))
    index.append(name)

with open(os.path.join(ROOT, "README.md"), "w") as f:
    f.write("# Naruto Clan's & All Their Info\n\n"
            "Every Naruto clan: history, specialty/kekkei genkai, known members, "
            "one folder and one PDF per clan.\n\n## Clans\n\n" +
            "\n".join(f"- [{n}]({n}/) - [{n}-Clan.pdf]({n}/{n}-Clan.pdf)" for n in index) +
            "\n\n## About frames\n\nEvery-frame extraction of clan members is not included: "
            "frames are copyrighted episode stills, and a full series would be millions "
            "of images. Each clan folder has an appearances.md index for episode/chapter "
            "references instead.\n")
print("clans:", len(index))
print("\n".join(index))
