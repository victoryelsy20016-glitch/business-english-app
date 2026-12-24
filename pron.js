/* ===== PRÁCTICA DE PRONUNCIACIÓN (Unidades 1–12) =====
   25 palabras por unidad, todas sacadas de la unidad: nuevas para un B1+ (n) o conocidas pero traicioneras (k).
   Línea: palabra | transcripción británica | sílabas (la fuerte en MAYÚSCULAS) | n/k | qué suele fallar | consejo | otras formas que vale reconocer
   Qué falla (para Language Analytics): stress = acento · silent = letras mudas · drop = sílaba que se pierde · vowel = vocal · sound = consonante · ending = final */
const PRON_RAW = {
1: `
colleague|ˈkɒliːɡ|COL-league|k|silent|Two syllables, and it ends in a hard "g". Don't say the "ue".|colleagues
interesting|ˈɪntrəstɪŋ|IN-tres-ting|k|drop|Most people say three syllables, not four: the first "e" disappears.|
rapport|ræˈpɔː|ra-PPORT|n|silent|The final "t" is silent. It rhymes with "more".|
recruit|rɪˈkruːt|re-CRUIT|n|vowel|"ui" is one long sound, as in "fruit".|
career|kəˈrɪə|ca-REER|k|stress|The stress is on the second part. The first "a" is very weak.|
expertise|ˌekspɜːˈtiːz|ex-per-TISE|n|stress|The stress is at the end, and it ends like "please" – not like "advertise".|
engineer|ˌendʒɪˈnɪə|en-gi-NEER|k|stress|The stress is on the last syllable.|
accountant|əˈkaʊntənt|a-CCOUN-tant|n|vowel|"ou" sounds like "now". The first and last vowels are weak.|
hospitality|ˌhɒspɪˈtæləti|hos-pi-TAL-i-ty|n|stress|The stress moves to "tal", not to the beginning.|
responsibilities|rɪˌspɒnsəˈbɪlətiz|re-spon-si-BIL-i-ties|n|stress|Six syllables, with the main stress on "bil".|
currently|ˈkʌrəntli|CUR-rent-ly|k|vowel|The first vowel is the one in "cup", not the one in "blue".|
conference|ˈkɒnfərəns|CON-ference|k|stress|The stress is on the first syllable: CON-, not -FER-.|
client|ˈklaɪənt|CLI-ent|k|vowel|"i" sounds like "eye": CLY-ent.|clients
business|ˈbɪznəs|BUSI-ness|k|drop|Only two syllables: BIZ-ness. The "i" is silent.|
experience|ɪkˈspɪəriəns|ex-PE-ri-ence|k|stress|The stress is on "pe", which sounds like "peer".|
logistics|ləˈdʒɪstɪks|lo-GIS-tics|n|sound|The "g" is soft, as in "job".|
sustainability|səˌsteɪnəˈbɪləti|sus-tain-a-BIL-i-ty|n|stress|Six syllables, with the main stress on "bil".|
revenue|ˈrevənjuː|REV-e-nue|n|stress|The stress is at the beginning. The end sounds like "new".|
specific|spəˈsɪfɪk|spe-CIF-ic|k|stress|Start with "s", not "es". The stress is in the middle.|
analysis|əˈnæləsɪs|a-NAL-y-sis|n|stress|The stress is on the second syllable: a-NAL-.|
furniture|ˈfɜːnɪtʃə|FUR-ni-ture|k|ending|"-ture" sounds like "cher".|
challenging|ˈtʃælɪndʒɪŋ|CHAL-leng-ing|k|sound|Start with "ch" as in "chair". The "g" in the middle is soft.|
contract|ˈkɒntrækt|CON-tract|k|stress|The noun has the stress at the beginning. Say the final "ct" clearly.|contracts
medicine|ˈmedsən|MED-i-cine|k|drop|Many British speakers say only two syllables: MED-sin.|
university|ˌjuːnɪˈvɜːsəti|u-ni-VER-si-ty|k|stress|It starts with "you", and the stress is on "ver".|`,
2: `
schedule|ˈʃedjuːl|SCHED-ule|k|sound|British: SHED-yool. American: SKED-jool. Both are correct.|schedules
immediately|ɪˈmiːdiətli|im-ME-di-ate-ly|n|stress|The stress is on "me", which is long.|
thread|θred|THREAD|n|sound|Put your tongue between your teeth for "th". It rhymes with "red".|threads
quote|kwəʊt|QUOTE|n|sound|Start with "kw", with rounded lips.|quotes
received|rɪˈsiːvd|re-CEIVED|k|ending|Only two syllables: "ceived" sounds like "seevd".|receive
misunderstanding|ˌmɪsʌndəˈstændɪŋ|mis-un-der-STAND-ing|n|stress|Five syllables, with the main stress on "stand".|
necessary|ˈnesəsəri|NE-ces-sa-ry|k|stress|The stress is at the beginning. Both "c" and "ss" sound like "s".|
atmosphere|ˈætməsfɪə|AT-mos-phere|n|stress|The stress is on "at". The end sounds like "fear".|
attach|əˈtætʃ|a-TTACH|n|stress|The stress is at the end. The end is "ch", as in "catch".|
shipment|ˈʃɪpmənt|SHIP-ment|n|vowel|The "i" is short: "ship", not "sheep".|
wondering|ˈwʌndərɪŋ|WON-der-ing|k|vowel|"won" sounds like "one".|
description|dɪˈskrɪpʃən|de-SCRIP-tion|k|ending|"-tion" sounds like "shun".|
interrupt|ˌɪntəˈrʌpt|in-ter-RUPT|n|stress|The stress is at the end. Say both "p" and "t".|
unfortunately|ʌnˈfɔːtʃənətli|un-FOR-tu-nate-ly|k|sound|"tu" sounds like "ch": un-FOR-chuh-nut-lee.|
punctuation|ˌpʌŋktʃuˈeɪʃən|punc-tu-A-tion|n|sound|"tu" sounds like "choo".|
sensitive|ˈsensətɪv|SEN-si-tive|n|ending|The ending is short: "-tiv", not "-teev".|
roughly|ˈrʌfli|ROUGH-ly|n|sound|"gh" sounds like "f": RUFF-lee.|
communication|kəˌmjuːnɪˈkeɪʃən|com-mu-ni-CA-tion|k|stress|Five syllables, with the main stress on "ca", which sounds like "kay".|
decisions|dɪˈsɪʒənz|de-CI-sions|k|sound|"si" is the soft sound in "television", not "sh".|decision
candidate|ˈkændɪdət|CAN-di-date|n|ending|The end is usually weak: "-dut", not "-date".|candidates
written|ˈrɪtən|WRIT-ten|k|silent|The "w" is silent. The "i" is short.|
through|θruː|THROUGH|k|silent|"gh" is silent. It sounds the same as "threw".|threw,thru
messages|ˈmesɪdʒɪz|MES-sa-ges|k|ending|"-sage" sounds like "sidge". The plural adds one more syllable.|message
container|kənˈteɪnə|con-TAIN-er|n|stress|The stress is on "tain". The first vowel is weak.|containers
goods|ɡʊdz|GOODS|n|vowel|The vowel is short, as in "book".|`,
3: `
department|dɪˈpɑːtmənt|de-PART-ment|k|stress|The stress is on "part". The end is weak.|departments
warehouse|ˈweəhaʊs|WARE-house|n|vowel|"ware" sounds the same as "wear".|
supplier|səˈplaɪə|su-PPLI-er|n|vowel|"pli" sounds like "ply": suh-PLY-er.|suppliers
induction|ɪnˈdʌkʃən|in-DUC-tion|n|vowel|"duc" has the vowel in "cup".|
invoice|ˈɪnvɔɪs|IN-voice|n|stress|The stress is at the beginning: IN-voice.|invoices
finance|ˈfaɪnæns|FI-nance|k|vowel|"fi" sounds like "fye".|
budget|ˈbʌdʒɪt|BUD-get|k|sound|"dg" is one sound, as in "bridge". The "t" is not silent.|
launch|lɔːntʃ|LAUNCH|n|vowel|"au" is one long sound, as in "law".|
flavour|ˈfleɪvə|FLA-vour|n|ending|"fla" sounds like "flay". The end is a weak "ver".|flavor,flavours,flavors
hierarchy|ˈhaɪərɑːki|HI-er-ar-chy|n|sound|"ch" sounds like "k": HIGH-er-ar-kee.|
ingredients|ɪnˈɡriːdiənts|in-GRE-di-ents|n|stress|The stress is on "gre", which sounds like "gree".|ingredient
sustainable|səˈsteɪnəbəl|sus-TAIN-a-ble|n|ending|"-able" is weak: "uh-bul", not "able".|
protein|ˈprəʊtiːn|PRO-tein|n|vowel|"tein" sounds like "teen". Only two syllables.|
freight|freɪt|FREIGHT|n|silent|"gh" is silent. It rhymes with "late".|
temperature|ˈtemprətʃə|TEM-pera-ture|k|drop|Many people say three syllables: TEM-pruh-cher.|temperatures
machinery|məˈʃiːnəri|ma-CHI-ne-ry|n|sound|"ch" sounds like "sh": muh-SHEE-nuh-ree.|
founded|ˈfaʊndɪd|FOUND-ed|n|ending|After "d", "-ed" is a full syllable: two in total.|
employee|ɪmˈplɔɪiː|em-PLOY-ee|k|stress|The end is a long "ee". The stress is usually on "ploy".|employees
quality|ˈkwɒləti|QUAL-i-ty|k|vowel|"qua" has the vowel in "hot".|
supervisor|ˈsuːpəvaɪzə|SU-per-vi-sor|n|stress|The stress is at the beginning. "vi" sounds like "vie".|
building|ˈbɪldɪŋ|BUILD-ing|k|silent|The "u" is silent: BILL-ding.|buildings
receptionist|rɪˈsepʃənɪst|re-CEP-tion-ist|n|stress|The stress is on "cep". Here you do say the "p".|
culture|ˈkʌltʃə|CUL-ture|k|ending|"-ture" sounds like "cher".|
criteria|kraɪˈtɪəriə|cri-TE-ri-a|n|vowel|"cri" sounds like "cry".|
analyst|ˈænəlɪst|AN-a-lyst|n|stress|The stress is at the beginning, unlike "analysis".|analysts`,
4: `
agenda|əˈdʒendə|a-GEN-da|n|sound|The "g" is soft, as in "general".|
minutes|ˈmɪnɪts|MIN-utes|k|vowel|"utes" is short: MIN-its.|minute
agreement|əˈɡriːmənt|a-GREE-ment|k|stress|The stress is on "gree". The ends are weak.|agreements
issue|ˈɪʃuː|IS-sue|k|sound|"ss" sounds like "sh": ISH-oo.|issues
postpone|pəʊstˈpəʊn|post-PONE|n|stress|The stress is on "pone". Don't say the final "e".|
decline|dɪˈklaɪn|de-CLINE|n|vowel|"cline" rhymes with "line".|
hybrid|ˈhaɪbrɪd|HY-brid|n|vowel|"hy" sounds like "high".|
opinions|əˈpɪnjənz|o-PIN-ions|k|stress|Three syllables, with the stress on "pin".|opinion
disagree|ˌdɪsəˈɡriː|dis-a-GREE|k|stress|The stress is at the end.|
suggestions|səˈdʒestʃənz|sug-GES-tions|k|sound|The "g" is soft, and "tion" sounds like "chun".|suggestion
designs|dɪˈzaɪnz|de-SIGNS|k|silent|The "g" is silent, and "s" sounds like "z".|design
distributors|dɪˈstrɪbjətəz|dis-TRIB-u-tors|n|stress|The stress is on "trib".|distributor
productive|prəˈdʌktɪv|pro-DUC-tive|n|vowel|"duc" has the vowel in "cup".|
enthusiast|ɪnˈθjuːziæst|en-THU-si-ast|n|sound|Put your tongue between your teeth for "th". "s" sounds like "z".|
circulate|ˈsɜːkjəleɪt|CIR-cu-late|n|stress|The stress is at the beginning. "cir" sounds like "sir".|
interruptions|ˌɪntəˈrʌpʃənz|in-ter-RUP-tions|n|stress|The main stress is on "rup".|interruption
maximum|ˈmæksɪməm|MAX-i-mum|k|stress|The stress is at the beginning. The end is weak.|
dietary|ˈdaɪətəri|DI-e-ta-ry|n|vowel|"di" sounds like "die".|
proposal|prəˈpəʊzəl|pro-PO-sal|n|sound|The "s" sounds like "z".|proposals
thoughts|θɔːts|THOUGHTS|k|silent|"gh" is silent. Start with your tongue between your teeth.|thought
absolutely|ˌæbsəˈluːtli|ab-so-LUTE-ly|k|stress|The main stress is on "lute".|
experiment|ɪkˈsperɪmənt|ex-PER-i-ment|n|stress|The stress is on "per", as in "very".|
typical|ˈtɪpɪkəl|TYP-i-cal|k|vowel|The "y" is a short "i", as in "tip".|
enough|ɪˈnʌf|e-NOUGH|k|sound|"gh" sounds like "f".|
deadline|ˈdedlaɪn|DEAD-line|n|vowel|"dead" has a short "e", as in "red".|deadlines`,
5: `
calendar|ˈkæləndə|CAL-en-dar|k|stress|The stress is at the beginning: CAL-, not -DAR.|
appointment|əˈpɔɪntmənt|a-PPOINT-ment|k|stress|The stress is on "point". The ends are weak.|appointments
battery|ˈbætəri|BAT-te-ry|k|drop|Often only two syllables: BAT-tree.|
inconvenience|ˌɪnkənˈviːniəns|in-con-VE-ni-ence|n|stress|The stress is on "ve", which is long.|
clarify|ˈklærɪfaɪ|CLAR-i-fy|n|ending|The end sounds like "fye".|
difference|ˈdɪfrəns|DIF-ference|k|drop|Often only two syllables: DIF-rence.|
available|əˈveɪləbəl|a-VAIL-a-ble|k|stress|The stress is on "vail". "-able" is weak: "uh-bul".|
noisy|ˈnɔɪzi|NOI-sy|k|sound|The "s" sounds like "z".|
recorded|rɪˈkɔːdɪd|re-CORD-ed|k|ending|After "d", "-ed" is a full syllable: three in total.|
apologising|əˈpɒlədʒaɪzɪŋ|a-POL-o-gi-sing|n|stress|The stress is on "pol". The "g" is soft.|apologizing
technical|ˈteknɪkəl|TECH-ni-cal|k|sound|"ch" sounds like "k".|
arrangement|əˈreɪndʒmənt|a-RRANGE-ment|n|vowel|"rrange" rhymes with "change".|arrangements
confirmation|ˌkɒnfəˈmeɪʃən|con-fir-MA-tion|n|stress|The stress moves to "ma": it's not like "confirm".|
unstable|ʌnˈsteɪbəl|un-STA-ble|n|vowel|"sta" sounds like "stay".|
flexible|ˈfleksəbəl|FLEX-i-ble|k|ending|The end is weak: "uh-bul".|
predictions|prɪˈdɪkʃənz|pre-DIC-tions|n|ending|"-tion" sounds like "shun". Say the "c" before it.|prediction
evidence|ˈevɪdəns|EV-i-dence|n|stress|The stress is at the beginning.|
punctuality|ˌpʌŋktʃuˈæləti|punc-tu-AL-i-ty|n|stress|The stress is on "al". "tu" sounds like "choo".|
newsletter|ˈnjuːzletə|NEWS-let-ter|n|sound|The first "s" sounds like "z".|newsletters
background|ˈbækɡraʊnd|BACK-ground|k|stress|The stress is at the beginning. Say the final "nd".|
possibly|ˈpɒsəbli|POS-si-bly|k|ending|Three syllables. The end is "-blee".|
answering|ˈɑːnsərɪŋ|AN-swer-ing|k|silent|The "w" is silent.|answer
travelling|ˈtrævəlɪŋ|TRAV-el-ling|k|stress|The stress is at the beginning. "v" is not "b": touch your lip with your teeth.|traveling
alternatively|ɔːlˈtɜːnətɪvli|al-TER-na-tive-ly|n|stress|The stress is on "ter".|
unpleasant|ʌnˈplezənt|un-PLEA-sant|n|vowel|"plea" has a short "e", as in "pen". "s" sounds like "z".|`,
6: `
itinerary|aɪˈtɪnərəri|i-TIN-e-ra-ry|n|stress|Start with "eye". The stress is on "tin".|
venue|ˈvenjuː|VEN-ue|n|ending|Two syllables: VEN-yoo.|venues
queue|kjuː|QUEUE|n|silent|It sounds just like the letter "Q".|q,cue,que
catering|ˈkeɪtərɪŋ|CA-ter-ing|n|vowel|"ca" sounds like "kay".|
delayed|dɪˈleɪd|de-LAYED|k|ending|Only two syllables: don't add one for "-ed".|
baggage|ˈbæɡɪdʒ|BAG-gage|k|ending|The end sounds like "idge": BAG-idge.|
departures|dɪˈpɑːtʃəz|de-PAR-tures|n|ending|"-ture" sounds like "cher".|departure
journalists|ˈdʒɜːnəlɪsts|JOUR-na-lists|n|vowel|"jour" has the same vowel as "her".|journalist
speciality|ˌspeʃiˈæləti|spe-ci-AL-i-ty|n|stress|Five syllables, with the stress on "al". Americans say "specialty".|specialty
uncomfortable|ʌnˈkʌmftəbəl|un-COMF-ta-ble|k|drop|Most people say four syllables: un-KUMF-tuh-bul.|
suitcase|ˈsuːtkeɪs|SUIT-case|k|vowel|"suit" rhymes with "fruit".|suitcases
knives|naɪvz|KNIVES|k|silent|The "k" is silent.|
salaries|ˈsæləriz|SAL-a-ries|k|stress|The stress is at the beginning.|salary
delighted|dɪˈlaɪtɪd|de-LIGHT-ed|n|ending|After "t", "-ed" is a full syllable: three in total.|
guests|ɡests|GUESTS|k|silent|The "u" is silent. Say the final "sts" slowly.|guest,guessed
restaurant|ˈrestrɒnt|RES-tau-rant|k|drop|Often only two syllables: REST-ront.|restaurants
cancelled|ˈkænsəld|CAN-celled|k|ending|Only two syllables. The end is "suld".|canceled
completely|kəmˈpliːtli|com-PLETE-ly|k|stress|The stress is on "plete". Don't say the final "e" of "complete".|
impressive|ɪmˈpresɪv|im-PRES-sive|n|ending|"ss" is a clear "s", and the end is short: "-siv".|
gallery|ˈɡæləri|GAL-le-ry|k|stress|The stress is at the beginning.|
recommendation|ˌrekəmenˈdeɪʃən|rec-om-men-DA-tion|n|stress|Five syllables, with the main stress on "da".|recommendations
flight|flaɪt|FLIGHT|k|silent|"gh" is silent. It rhymes with "light".|flights
connecting|kəˈnektɪŋ|con-NECT-ing|k|stress|The stress is on "nect". The first vowel is weak.|
luggage|ˈlʌɡɪdʒ|LUG-gage|k|ending|The vowel is the one in "cup", and the end is "idge".|
either|ˈaɪðə|EI-ther|k|sound|Both EYE-ther and EE-ther are correct. "th" is soft, as in "this".|`,
7: `
complaint|kəmˈpleɪnt|com-PLAINT|n|stress|The stress is at the end. Say the final "nt".|complaints
faulty|ˈfɔːlti|FAUL-ty|n|vowel|"au" is one long sound, as in "law".|
damaged|ˈdæmɪdʒd|DAM-aged|n|ending|Two syllables: DAM-idjd. Not "dam-AGED".|damage
refund|ˈriːfʌnd|RE-fund|n|stress|The noun has the stress at the beginning: REE-fund.|refunds
replacement|rɪˈpleɪsmənt|re-PLACE-ment|n|stress|The stress is on "place".|
compensation|ˌkɒmpənˈseɪʃən|com-pen-SA-tion|n|stress|The main stress is on "sa", which sounds like "say".|
escalate|ˈeskəleɪt|ES-ca-late|n|stress|The stress is at the beginning.|
gesture|ˈdʒestʃə|GES-ture|n|sound|The "g" is soft: JES-cher.|gestures
apologise|əˈpɒlədʒaɪz|a-POL-o-gise|k|stress|The stress is on "pol". The end is "jize".|apologize
patience|ˈpeɪʃəns|PA-tience|n|sound|"ti" sounds like "sh": PAY-shunss.|patients
frustrating|frʌˈstreɪtɪŋ|frus-TRA-ting|n|vowel|"tra" sounds like "tray". Americans stress the first syllable.|
delivery|dɪˈlɪvəri|de-LIV-er-y|k|stress|The stress is on "liv". "v" is not "b".|deliveries
vegetarian|ˌvedʒəˈteəriən|veg-e-TAR-i-an|k|stress|The stress is on "tar", which rhymes with "air".|
sympathetic|ˌsɪmpəˈθetɪk|sym-pa-THET-ic|n|stress|The stress is on "thet", with your tongue between your teeth.|
sincerely|sɪnˈsɪəli|sin-CERE-ly|n|stress|The stress is on "cere", which sounds like "seer".|
hesitate|ˈhezɪteɪt|HES-i-tate|n|sound|The "s" sounds like "z". Say a soft "h".|
recovery|rɪˈkʌvəri|re-COV-er-y|n|vowel|"cov" has the vowel in "cup".|
excuses|ɪkˈskjuːsɪz|ex-CU-ses|n|sound|In the noun, the "s" is a real "s". In the verb, it is "z".|excuse
disappointment|ˌdɪsəˈpɔɪntmənt|dis-a-PPOINT-ment|n|stress|The main stress is on "point".|
charged|tʃɑːdʒd|CHARGED|k|ending|Only one syllable: don't add one for "-ed".|charge
swap|swɒp|SWAP|n|vowel|The vowel is the one in "hot".|swaps
honestly|ˈɒnɪstli|HON-est-ly|k|silent|The "h" is silent.|
paradox|ˈpærədɒks|PAR-a-dox|n|stress|The stress is at the beginning.|
toughest|ˈtʌfɪst|TOUGH-est|n|sound|"gh" sounds like "f": TUFF-est.|tough
responsible|rɪˈspɒnsəbəl|re-SPON-si-ble|k|stress|The stress is on "spon". The end is weak: "uh-bul".|`,
8: `
feature|ˈfiːtʃə|FEA-ture|n|ending|Two syllables: FEE-cher.|features
benefit|ˈbenɪfɪt|BEN-e-fit|k|stress|The stress is at the beginning.|benefits
durable|ˈdjʊərəbəl|DU-ra-ble|n|ending|The end is weak: "ruh-bul".|
competitor|kəmˈpetɪtə|com-PET-i-tor|n|stress|The stress is on "pet", not at the beginning.|competitors
unique|juːˈniːk|u-NIQUE|n|silent|It starts with "you" and ends in "k": yoo-NEEK.|
recyclable|ˌriːˈsaɪkləbəl|re-CY-cla-ble|n|stress|The stress is on "cy", which sounds like "sigh".|
comfortable|ˈkʌmftəbəl|COMF-ta-ble|k|drop|Only three syllables: KUMF-tuh-bul.|
chocolate|ˈtʃɒklət|CHOC-late|k|drop|Only two syllables: CHOK-lut.|
ergonomic|ˌɜːɡəˈnɒmɪk|er-go-NOM-ic|n|stress|The stress is on "nom".|
distractions|dɪˈstrækʃənz|dis-TRAC-tions|n|stress|The stress is on "trac".|distraction
guarantee|ˌɡærənˈtiː|gua-ran-TEE|n|silent|The "u" is silent, and the stress is at the end.|
weight|weɪt|WEIGHT|k|silent|"gh" is silent. It sounds the same as "wait".|wait
favourite|ˈfeɪvərɪt|FA-vou-rite|k|ending|The end is "rit", not "rite". Often two syllables: FAYV-rit.|favorite
lightweight|ˈlaɪtweɪt|LIGHT-weight|n|silent|"gh" is silent twice.|
waterproof|ˈwɔːtəpruːf|WA-ter-proof|n|stress|The stress is at the beginning.|
average|ˈævərɪdʒ|AV-er-age|k|drop|Often only two syllables: AV-ridge.|
category|ˈkætəɡəri|CAT-e-go-ry|k|stress|The stress is at the beginning: CAT-.|
popular|ˈpɒpjələ|POP-u-lar|k|stress|The stress is at the beginning. "u" sounds like "you".|
adjust|əˈdʒʌst|a-DJUST|n|silent|The "d" is not separate: uh-JUST.|
comparison|kəmˈpærɪsən|com-PAR-i-son|n|stress|The stress is on "par", as in "parrot".|comparisons
environment|ɪnˈvaɪrənmənt|en-VI-ron-ment|k|stress|The stress is on "vi", which sounds like "vie".|
healthier|ˈhelθiə|HEAL-thi-er|k|vowel|"heal" here has a short "e", as in "help".|
irregular|ɪˈreɡjələ|ir-REG-u-lar|n|stress|The stress is on "reg".|
storage|ˈstɔːrɪdʒ|STOR-age|n|ending|The end sounds like "idge": STOR-idge.|
expensive|ɪkˈspensɪv|ex-PEN-sive|k|ending|The end is short: "-siv", not "-seev".|`,
9: `
campaign|kæmˈpeɪn|cam-PAIGN|n|silent|The "g" is silent: cam-PAIN.|campaigns
awareness|əˈweənəs|a-WARE-ness|n|vowel|"ware" sounds the same as "wear".|
influencer|ˈɪnfluənsə|IN-flu-en-cer|k|stress|The stress is at the beginning.|influencers
engagement|ɪnˈɡeɪdʒmənt|en-GAGE-ment|n|stress|The stress is on "gage", which rhymes with "page".|
conversion|kənˈvɜːʃən|con-VER-sion|n|ending|The end sounds like "shun".|conversions
advertisement|ədˈvɜːtɪsmənt|ad-VER-tise-ment|k|stress|British: the stress is on "ver". American: ad-ver-TISE-ment.|advertisements
survey|ˈsɜːveɪ|SUR-vey|n|stress|The noun has the stress at the beginning. The end rhymes with "day".|surveys
exceeded|ɪkˈsiːdɪd|ex-CEED-ed|n|ending|After "d", "-ed" is a full syllable: ik-SEE-did.|exceed
investment|ɪnˈvestmənt|in-VEST-ment|n|stress|The stress is on "vest".|investments
convenience|kənˈviːniəns|con-VE-ni-ence|n|stress|The stress is on "ve", which is long.|
consumer|kənˈsjuːmə|con-SU-mer|n|stress|The stress is on "su". The first vowel is weak.|consumers
percentage|pəˈsentɪdʒ|per-CEN-tage|n|stress|The stress is on "cen". The end is "tidge".|percentages
negative|ˈneɡətɪv|NEG-a-tive|k|stress|The stress is at the beginning.|
viral|ˈvaɪrəl|VI-ral|n|vowel|"vi" sounds like "vie".|
decimals|ˈdesɪməlz|DEC-i-mals|n|stress|The stress is at the beginning. The "c" sounds like "s".|decimal
embarrassing|ɪmˈbærəsɪŋ|em-BAR-rass-ing|n|stress|The stress is on "bar", as in "barrel".|
tradition|trəˈdɪʃən|tra-DI-tion|k|stress|The stress is on "di". The first "a" is weak.|traditions
promote|prəˈməʊt|pro-MOTE|n|stress|The stress is at the end.|
expectations|ˌekspekˈteɪʃənz|ex-pec-TA-tions|n|stress|The main stress is on "ta".|expectation
figures|ˈfɪɡəz|FIG-ures|n|ending|British: FIG-uz. American: FIG-yurz.|figure
discovered|dɪˈskʌvəd|dis-COV-ered|k|ending|Three syllables: "-ed" is only a "d" here.|discover
stock|stɒk|STOCK|n|sound|Start with "st", not "est".|stocks
targeted|ˈtɑːɡɪtɪd|TAR-get-ed|n|ending|Three syllables. The "g" is hard, as in "get".|
magazine|ˌmæɡəˈziːn|mag-a-ZINE|k|stress|The stress is usually at the end.|magazines
reach|riːtʃ|REACH|n|vowel|The vowel is long. With a short vowel you say "rich".|`,
10: `
negotiate|nɪˈɡəʊʃieɪt|ne-GO-ti-ate|n|sound|"ti" sounds like "shee": ne-GOH-shee-ate.|
volume|ˈvɒljuːm|VOL-ume|n|stress|Two syllables, with the stress at the beginning.|volumes
discount|ˈdɪskaʊnt|DIS-count|k|stress|The noun has the stress at the beginning.|discounts
exclusivity|ˌekskluːˈsɪvəti|ex-clu-SIV-i-ty|n|stress|Five syllables, with the stress on "siv".|
concession|kənˈseʃən|con-CES-sion|n|sound|"ssion" sounds like "shun".|concessions
deadlock|ˈdedlɒk|DEAD-lock|n|vowel|"dead" has a short "e", as in "red".|
compromise|ˈkɒmprəmaɪz|COM-pro-mise|n|ending|The stress is at the beginning, and the end sounds like "eyes".|
alternative|ɔːlˈtɜːnətɪv|al-TER-na-tive|n|stress|The stress is on "ter".|alternatives
tentative|ˈtentətɪv|TEN-ta-tive|n|stress|The stress is at the beginning.|
separate|ˈseprət|SEP-rate|k|drop|The adjective has two syllables: SEP-rut.|
minimum|ˈmɪnɪməm|MIN-i-mum|k|stress|The stress is at the beginning. The end is weak.|
neither|ˈnaɪðə|NEI-ther|k|sound|Both NYE-ther and NEE-ther are correct. "th" is soft, as in "this".|
reduction|rɪˈdʌkʃən|re-DUC-tion|n|vowel|"duc" has the vowel in "cup".|reductions
especially|ɪˈspeʃəli|es-PE-cial-ly|k|sound|"ci" sounds like "sh".|
confident|ˈkɒnfɪdənt|CON-fi-dent|n|stress|The stress is at the beginning.|
bargaining|ˈbɑːɡənɪŋ|BAR-gain-ing|n|vowel|"gain" is weak here: BAR-gun-ing.|bargain
languages|ˈlæŋɡwɪdʒɪz|LAN-gua-ges|k|ending|Three syllables. "guage" sounds like "gwidge".|language
emotional|ɪˈməʊʃənəl|e-MO-tion-al|k|stress|The stress is on "mo".|
conditions|kənˈdɪʃənz|con-DI-tions|n|stress|The stress is on "di".|condition
final|ˈfaɪnəl|FI-nal|k|vowel|"fi" sounds like "fye".|finals
provided|prəˈvaɪdɪd|pro-VI-ded|n|ending|Three syllables: after "d", "-ed" is a full syllable.|
incorrect|ˌɪnkəˈrekt|in-co-RRECT|k|stress|The stress is at the end. Say the final "ct".|
terms|tɜːmz|TERMS|n|vowel|The vowel is the one in "her". The "s" sounds like "z".|term
creative|kriˈeɪtɪv|cre-A-tive|k|stress|Three syllables: kree-AY-tiv.|
paperwork|ˈpeɪpəwɜːk|PA-per-work|n|vowel|"work" has the vowel in "her", not the one in "fork".|`,
11: `
increase|ˈɪnkriːs|IN-crease|n|stress|Noun: IN-crease. Verb: in-CREASE. The end is a real "s".|increases
decrease|ˈdiːkriːs|DE-crease|n|stress|Noun: DE-crease. Verb: de-CREASE.|decreases
fluctuate|ˈflʌktʃueɪt|FLUC-tu-ate|n|sound|"tu" sounds like "choo".|fluctuated
dramatically|drəˈmætɪkli|dra-MAT-i-cally|n|drop|Four syllables: "-ically" sounds like "ikly".|
steadily|ˈstedɪli|STEAD-i-ly|n|vowel|"stea" has a short "e", as in "red".|
quarter|ˈkwɔːtə|QUAR-ter|n|sound|Start with "kw", with rounded lips.|quarters
forecast|ˈfɔːkɑːst|FORE-cast|n|stress|The stress is at the beginning. Say the final "st".|forecasts
audience|ˈɔːdiəns|AU-di-ence|n|vowel|"au" is one long sound, as in "law".|
slightly|ˈslaɪtli|SLIGHT-ly|n|silent|"gh" is silent.|
sharply|ˈʃɑːpli|SHARP-ly|n|sound|Start with "sh", not "ch".|
profitable|ˈprɒfɪtəbəl|PROF-i-ta-ble|n|stress|The stress is at the beginning. The end is weak: "uh-bul".|
conclusion|kənˈkluːʒən|con-CLU-sion|n|sound|"si" is the soft sound in "television".|
emphasis|ˈemfəsɪs|EM-pha-sis|n|stress|The stress is at the beginning. "ph" sounds like "f".|
presentation|ˌprezənˈteɪʃən|pre-sen-TA-tion|k|stress|The main stress is on "ta". The "s" sounds like "z".|presentations
successful|səkˈsesfəl|suc-CESS-ful|k|stress|The first "cc" sounds like "ks": suk-SESS-ful.|
structure|ˈstrʌktʃə|STRUC-ture|n|ending|Start with "str", not "estr". The end is "cher".|
accurately|ˈækjərətli|AC-cu-rate-ly|n|stress|The stress is at the beginning. "rate" is weak: "rut".|
readable|ˈriːdəbəl|READ-a-ble|n|ending|The end is weak: "uh-bul".|
peak|piːk|PEAK|n|vowel|The vowel is long. With a short vowel you say "pick".|peek
level|ˈlevəl|LEV-el|k|stress|The stress is at the beginning. "v" is not "b".|levels
divided|dɪˈvaɪdɪd|di-VI-ded|k|ending|Three syllables: after "d", "-ed" is a full syllable.|
question|ˈkwestʃən|QUES-tion|k|sound|"tion" sounds like "chun" here, not "shun".|questions
january|ˈdʒænjuəri|JAN-u-a-ry|k|sound|Start with "j" as in "job", not "y".|
regularly|ˈreɡjələli|REG-u-lar-ly|k|stress|The stress is at the beginning.|
effectively|ɪˈfektɪvli|e-FFEC-tive-ly|n|stress|The stress is on "fec".|`,
12: `
leadership|ˈliːdəʃɪp|LEA-der-ship|n|vowel|"lea" is long, and "ship" is short.|
delegate|ˈdelɪɡeɪt|DEL-e-gate|n|stress|The stress is at the beginning. In the verb, the end is "gate".|
empower|ɪmˈpaʊə|em-POW-er|n|vowel|"pow" rhymes with "now".|
motivate|ˈməʊtɪveɪt|MO-ti-vate|n|stress|The stress is at the beginning.|
constructive|kənˈstrʌktɪv|con-STRUC-tive|n|stress|The stress is on "struc", with the vowel in "cup".|
strengths|streŋkθs|STRENGTHS|n|ending|One syllable. Say "streng", then "th", then "s" – slowly at first.|strength
weaknesses|ˈwiːknəsɪz|WEAK-ness-es|n|ending|Three syllables: the plural adds one.|weakness
promotion|prəˈməʊʃən|pro-MO-tion|n|stress|The stress is on "mo".|promotions
relocate|ˌriːləʊˈkeɪt|re-lo-CATE|n|stress|British: the stress is at the end. American: RE-lo-cate.|
mentor|ˈmentɔː|MEN-tor|n|ending|The end is a full "tor", as in "more".|mentors
encourage|ɪnˈkʌrɪdʒ|en-COUR-age|n|vowel|"cour" has the vowel in "cup". The end is "idge".|
interviewer|ˈɪntəvjuːə|IN-ter-view-er|n|stress|The stress is at the beginning.|interviewers
psychological|ˌsaɪkəˈlɒdʒɪkəl|psy-cho-LOG-i-cal|n|silent|The "p" is silent, and "ch" sounds like "k".|
opportunity|ˌɒpəˈtjuːnəti|op-por-TU-ni-ty|k|stress|The main stress is on "tu".|opportunities
character|ˈkærəktə|CHAR-ac-ter|n|sound|"ch" sounds like "k". The stress is at the beginning.|characters
development|dɪˈveləpmənt|de-VEL-op-ment|k|stress|The stress is on "vel".|developments
coordinator|kəʊˈɔːdɪneɪtə|co-OR-di-na-tor|n|stress|"co-or" is two syllables. The stress is on "or".|
adviser|ədˈvaɪzə|ad-VI-ser|n|sound|The "s" sounds like "z".|advisor
balance|ˈbæləns|BAL-ance|k|stress|The stress is at the beginning. The end is weak.|
trust|trʌst|TRUST|k|vowel|The vowel is the one in "cup".|
employer|ɪmˈplɔɪə|em-PLOY-er|n|ending|It ends in a weak "er". "Employee" ends in a long "ee".|employers
private|ˈpraɪvət|PRI-vate|k|ending|The end is weak: PRY-vut.|
challenge|ˈtʃælɪndʒ|CHAL-lenge|k|sound|Start with "ch" as in "chair", not "sh".|challenges
efficient|ɪˈfɪʃənt|e-FFI-cient|n|sound|"ci" sounds like "sh".|
excellent|ˈeksələnt|EX-cel-lent|k|stress|The stress is at the beginning.|`
};
/* Americano: palabra | transcripción | sílabas (solo si cambia el acento) | consejo (solo si cambia). Si una palabra no está aquí, se escribe igual que en británico. */
const PRON_US = Object.fromEntries(`
colleague|ˈkɑːliːɡ
rapport|ræˈpɔːr
career|kəˈrɪr
expertise|ˌekspərˈtiːz
engineer|ˌendʒɪˈnɪr
hospitality|ˌhɑːspɪˈtæləti
responsibilities|rɪˌspɑːnsəˈbɪlətiz
currently|ˈkɜːrəntli||In American English the first vowel is the one in "her".
conference|ˈkɑːnfərəns
experience|ɪkˈspɪriəns
revenue|ˈrevənuː
furniture|ˈfɜːrnɪtʃər
contract|ˈkɑːntrækt
medicine|ˈmedɪsən||Americans say three syllables: MED-uh-sin. The stress is at the beginning.
university|ˌjuːnɪˈvɜːrsəti
schedule|ˈskedʒuːl||American: SKED-jool, with "sk". British: SHED-yool.
quote|kwoʊt
misunderstanding|ˌmɪsʌndərˈstændɪŋ
necessary|ˈnesəseri
atmosphere|ˈætməsfɪr
unfortunately|ʌnˈfɔːrtʃənətli
container|kənˈteɪnər
department|dɪˈpɑːrtmənt
warehouse|ˈwerhaʊs
supplier|səˈplaɪər
flavour|ˈfleɪvər
hierarchy|ˈhaɪərɑːrki
protein|ˈproʊtiːn
temperature|ˈtemprətʃər
quality|ˈkwɑːləti
supervisor|ˈsuːpərvaɪzər
culture|ˈkʌltʃər
criteria|kraɪˈtɪriə
postpone|poʊstˈpoʊn
distributors|dɪˈstrɪbjətərz
enthusiast|ɪnˈθuːziæst
circulate|ˈsɜːrkjəleɪt
dietary|ˈdaɪəteri
proposal|prəˈpoʊzəl
calendar|ˈkæləndər
clarify|ˈklerəfaɪ
recorded|rɪˈkɔːrdɪd
apologising|əˈpɑːlədʒaɪzɪŋ
confirmation|ˌkɑːnfərˈmeɪʃən
newsletter|ˈnuːzletər
possibly|ˈpɑːsəbli
answering|ˈænsərɪŋ
alternatively|ɔːlˈtɜːrnətɪvli
itinerary|aɪˈtɪnəreri
departures|dɪˈpɑːrtʃərz
journalists|ˈdʒɜːrnəlɪsts
uncomfortable|ʌnˈkʌmftərbəl
restaurant|ˈrestərɑːnt|RES-tau-rant|Americans usually say three syllables: RES-tuh-rahnt.
recommendation|ˌrekəmənˈdeɪʃən
either|ˈiːðər||Americans usually say EE-ther. "th" is soft, as in "this".
compensation|ˌkɑːmpənˈseɪʃən
gesture|ˈdʒestʃər
apologise|əˈpɑːlədʒaɪz
frustrating|ˈfrʌstreɪtɪŋ|FRUS-tra-ting|American: the stress is at the beginning. British: frus-TRA-ting.
vegetarian|ˌvedʒəˈteriən
sincerely|sɪnˈsɪrli
charged|tʃɑːrdʒd
swap|swɑːp
honestly|ˈɑːnɪstli
paradox|ˈperədɑːks
responsible|rɪˈspɑːnsəbəl
feature|ˈfiːtʃər
durable|ˈdʊrəbəl
competitor|kəmˈpetɪtər
comfortable|ˈkʌmftərbəl
chocolate|ˈtʃɔːklət
ergonomic|ˌɜːrɡəˈnɑːmɪk
guarantee|ˌɡerənˈtiː
waterproof|ˈwɔːtərpruːf
category|ˈkætəɡɔːri
popular|ˈpɑːpjələr
comparison|kəmˈperɪsən
healthier|ˈhelθiər
irregular|ɪˈreɡjələr
awareness|əˈwernəs
influencer|ˈɪnfluənsər
conversion|kənˈvɜːrʒən||The end has the soft sound in "television", not "sh".
advertisement|ˌædvərˈtaɪzmənt|ad-ver-TISE-ment|American: the stress is on "tise", which sounds like "ties". British: ad-VER-tise-ment.
survey|ˈsɜːrveɪ
consumer|kənˈsuːmər
percentage|pərˈsentɪdʒ
embarrassing|ɪmˈberəsɪŋ
promote|prəˈmoʊt
figures|ˈfɪɡjərz||The end sounds like "yurz": FIG-yurz. British: FIG-uz.
discovered|dɪˈskʌvərd
stock|stɑːk
targeted|ˈtɑːrɡɪtɪd
magazine|ˈmæɡəziːn|MAG-a-zine|Americans often put the stress at the beginning; British speakers put it at the end.
negotiate|nɪˈɡoʊʃieɪt
volume|ˈvɑːljuːm
deadlock|ˈdedlɑːk
compromise|ˈkɑːmprəmaɪz
alternative|ɔːlˈtɜːrnətɪv
neither|ˈniːðər||Americans usually say NEE-ther. "th" is soft, as in "this".
confident|ˈkɑːnfɪdənt
bargaining|ˈbɑːrɡənɪŋ
emotional|ɪˈmoʊʃənəl
terms|tɜːrmz
paperwork|ˈpeɪpərwɜːrk
quarter|ˈkwɔːrtər
forecast|ˈfɔːrkæst
sharply|ˈʃɑːrpli
profitable|ˈprɑːfɪtəbəl
structure|ˈstrʌktʃər
January|ˈdʒænjueri
regularly|ˈreɡjələrli
leadership|ˈliːdərʃɪp
empower|ɪmˈpaʊər
motivate|ˈmoʊtɪveɪt
promotion|prəˈmoʊʃən
relocate|ˌriːˈloʊkeɪt|re-LO-cate|American: the stress is usually on "lo". British: re-lo-CATE.
mentor|ˈmentɔːr
encourage|ɪnˈkɜːrɪdʒ||In American English "cour" has the vowel in "her". The end is "idge".
interviewer|ˈɪntərvjuːər
psychological|ˌsaɪkəˈlɑːdʒɪkəl
opportunity|ˌɑːpərˈtuːnəti
character|ˈkerəktər
coordinator|koʊˈɔːrdɪneɪtər
adviser|ədˈvaɪzər
employer|ɪmˈplɔɪər`.trim().split('\n').map(l => { const [w, ipa, syl, tip] = l.split('|'); return [w, { ipa, syl, tip }]; }));
const PRON = Object.entries(PRON_RAW).map(([u, t]) => ({ unit: +u, words: t.trim().split('\n').map(l => {
  const [w, ipa, syl, k, tag, tip, alt] = l.split('|');
  const W = w === 'january' ? 'January' : w; return { w: W, us: PRON_US[W], ipa, syl, known: k === 'k', tag, tip, alt: alt ? alt.split(',') : [] }; }) }));
