// 100 Languages of Love Dataset
const LANGUAGES = [
  {"id":1,"language":"English","native":"I love you","romanized":"I love you","region":"Global / Germanic"},
  {"id":2,"language":"French","native":"Je t'aime","romanized":"Zhe tem","region":"France / Romance"},
  {"id":3,"language":"Spanish","native":"Te amo","romanized":"Teh ah-moh","region":"Spain & Latin America / Romance"},
  {"id":4,"language":"Italian","native":"Ti amo","romanized":"Tee ah-moh","region":"Italy / Romance"},
  {"id":5,"language":"German","native":"Ich liebe dich","romanized":"Ikh lee-buh deekh","region":"Germany / Germanic"},
  {"id":6,"language":"Portuguese","native":"Eu te amo","romanized":"Ew chee ah-moo","region":"Portugal & Brazil / Romance"},
  {"id":7,"language":"Russian","native":"Я тебя люблю","romanized":"Ya tebya lyublyu","region":"Russia / Slavic"},
  {"id":8,"language":"Japanese","native":"愛してる","romanized":"Aishiteru","region":"Japan / Japonic"},
  {"id":9,"language":"Chinese (Mandarin)","native":"我爱你","romanized":"Wǒ ài nǐ","region":"China / Sinitic"},
  {"id":10,"language":"Korean","native":"사랑해","romanized":"Saranghae","region":"Korea / Koreanic"},
  {"id":11,"language":"Hindi","native":"मैं तुमसे प्यार करता हूँ","romanized":"Main tumse pyaar karta hoon","region":"India / Indo-Aryan"},
  {"id":12,"language":"Bengali","native":"আমি তোমাকে ভালোবাসি","romanized":"Ami tomake bhalobashi","region":"India & Bangladesh / Indo-Aryan"},
  {"id":13,"language":"Arabic","native":"أحبك","romanized":"Uhibbuki / Uhibbuka","region":"Middle East / Semitic"},
  {"id":14,"language":"Turkish","native":"Seni seviyorum","romanized":"Seh-nee seh-vee-yoh-room","region":"Turkey / Turkic"},
  {"id":15,"language":"Dutch","native":"Ik hou van jou","romanized":"Ik how van yow","region":"Netherlands / Germanic"},
  {"id":16,"language":"Greek","native":"Σ' αγαπώ","romanized":"S'agapo","region":"Greece / Hellenic"},
  {"id":17,"language":"Polish","native":"Kocham cię","romanized":"Koh-hahm cheh","region":"Poland / Slavic"},
  {"id":18,"language":"Swedish","native":"Jag älskar dig","romanized":"Yahg el-skar dey","region":"Sweden / Germanic"},
  {"id":19,"language":"Norwegian","native":"Jeg elsker deg","romanized":"Yai el-sker dai","region":"Norway / Germanic"},
  {"id":20,"language":"Danish","native":"Jeg elsker dig","romanized":"Yai el-skahr dai","region":"Denmark / Germanic"},
  {"id":21,"language":"Finnish","native":"Minä rakastan sinua","romanized":"Mee-na rah-kas-tahn see-noo-ah","region":"Finland / Uralic"},
  {"id":22,"language":"Czech","native":"Miluji tě","romanized":"Mee-loo-yee tyeh","region":"Czech Republic / Slavic"},
  {"id":23,"language":"Hungarian","native":"Szeretlek","romanized":"Seh-ret-lek","region":"Hungary / Uralic"},
  {"id":24,"language":"Romanian","native":"Te iubesc","romanized":"Teh yoo-besk","region":"Romania / Romance"},
  {"id":25,"language":"Ukrainian","native":"Я тебе кохаю","romanized":"Ya tebe kokhayu","region":"Ukraine / Slavic"},
  {"id":26,"language":"Vietnamese","native":"Anh yêu em","romanized":"Ahn eew em","region":"Vietnam / Austroasiatic"},
  {"id":27,"language":"Thai","native":"ฉันรักเธอ","romanized":"Chan rak thoe","region":"Thailand / Kra-Dai"},
  {"id":28,"language":"Indonesian","native":"Aku cinta kamu","romanized":"Ah-koo chin-tah kah-moo","region":"Indonesia / Austronesian"},
  {"id":29,"language":"Malay","native":"Saya sayang awak","romanized":"Sah-yah sah-yahng ah-wak","region":"Malaysia / Austronesian"},
  {"id":30,"language":"Tagalog (Filipino)","native":"Mahal kita","romanized":"Mah-hahl kee-tah","region":"Philippines / Austronesian"},
  {"id":31,"language":"Swahili","native":"Nakupenda","romanized":"Nah-koo-pen-dah","region":"East Africa / Niger-Congo"},
  {"id":32,"language":"Hebrew","native":"אני אוהב אותך","romanized":"Ani ohev otach","region":"Israel / Semitic"},
  {"id":33,"language":"Persian (Farsi)","native":"دوستت دارم","romanized":"Dooset daram","region":"Iran / Indo-Iranian"},
  {"id":34,"language":"Urdu","native":"میں آپ سے محبت کرتا ہوں","romanized":"Main aap se mohabbat karta hoon","region":"Pakistan & India / Indo-Aryan"},
  {"id":35,"language":"Punjabi","native":"ਮੈਂ ਤੈਨੂੰ ਪਿਆਰ ਕਰਦਾ ਹਾਂ","romanized":"Main tainu pyaar karda haan","region":"India & Pakistan / Indo-Aryan"},
  {"id":36,"language":"Tamil","native":"நான் உன்னை காதலிக்கிறேன்","romanized":"Naan unnai kaadhalikkiren","region":"India & Sri Lanka / Dravidian"},
  {"id":37,"language":"Telugu","native":"నేను నిన్ను ప్రేమిస్తున్నాను","romanized":"Nenu ninnu premistunnanu","region":"India / Dravidian"},
  {"id":38,"language":"Marathi","native":"माझं तुझ्यावर प्रेम आहे","romanized":"Majha tujhyavar prem aahe","region":"India / Indo-Aryan"},
  {"id":39,"language":"Gujarati","native":"હું તને પ્રેમ કરું છું","romanized":"Hoon tane prem karun chhun","region":"India / Indo-Aryan"},
  {"id":40,"language":"Kannada","native":"ನಾನು ನಿನ್ನನ್ನು ಪ್ರೀತಿಸುತ್ತೇನೆ","romanized":"Naanu ninnannu preethisuththene","region":"India / Dravidian"},
  {"id":41,"language":"Malayalam","native":"ഞാൻ നിന്നെ സ്നേഹിക്കുന്നു","romanized":"Njan ninne snehikkunnu","region":"India / Dravidian"},
  {"id":42,"language":"Irish (Gaeilge)","native":"Tá grá agam duit","romanized":"Taw graw uh-gum ditch","region":"Ireland / Celtic"},
  {"id":43,"language":"Scottish Gaelic","native":"Tha gaol agam ort","romanized":"Hah gool ah-gum orst","region":"Scotland / Celtic"},
  {"id":44,"language":"Welsh","native":"Rwy'n dy garu di","romanized":"Rooin duh gah-ree dee","region":"Wales / Celtic"},
  {"id":45,"language":"Icelandic","native":"Ég elska þig","romanized":"Yehk el-skah thik","region":"Iceland / Germanic"},
  {"id":46,"language":"Bulgarian","native":"Обичам те","romanized":"Obicham te","region":"Bulgaria / Slavic"},
  {"id":47,"language":"Serbian","native":"Волим те","romanized":"Volim te","region":"Serbia / Slavic"},
  {"id":48,"language":"Croatian","native":"Volim te","romanized":"Voh-leem teh","region":"Croatia / Slavic"},
  {"id":49,"language":"Slovak","native":"Ľúbim ťa","romanized":"Lyoo-bim tya","region":"Slovakia / Slavic"},
  {"id":50,"language":"Slovenian","native":"Ljubim te","romanized":"Lyoo-beem teh","region":"Slovenia / Slavic"},
  {"id":51,"language":"Lithuanian","native":"Aš tave myliu","romanized":"Ash tah-veh mee-lyoo","region":"Lithuania / Baltic"},
  {"id":52,"language":"Latvian","native":"Es tevi mīlu","romanized":"Es teh-vee mee-loo","region":"Latvia / Baltic"},
  {"id":53,"language":"Estonian","native":"Ma armastan sind","romanized":"Mah ahr-mah-stahn sind","region":"Estonia / Uralic"},
  {"id":54,"language":"Albanian","native":"Të dua","romanized":"Tuh doo-ah","region":"Albania / Indo-European"},
  {"id":55,"language":"Macedonian","native":"Те сакам","romanized":"Te sakam","region":"North Macedonia / Slavic"},
  {"id":56,"language":"Georgian","native":"მიყვარხარ","romanized":"Mikvarkhar","region":"Georgia / Kartvelian"},
  {"id":57,"language":"Armenian","native":"Ես քեզ սիրում եմ","romanized":"Yes kez sirum em","region":"Armenia / Indo-European"},
  {"id":58,"language":"Azerbaijani","native":"Səni sevirəm","romanized":"Seh-nee seh-vee-ram","region":"Azerbaijan / Turkic"},
  {"id":59,"language":"Kazakh","native":"Мен сені сүйемін","romanized":"Men seni süyemin","region":"Kazakhstan / Turkic"},
  {"id":60,"language":"Uzbek","native":"Men seni sevaman","romanized":"Men seni sevaman","region":"Uzbekistan / Turkic"},
  {"id":61,"language":"Mongolian","native":"Би чамд хайртай","romanized":"Bi chamd khairtai","region":"Mongolia / Mongolic"},
  {"id":62,"language":"Nepali","native":"म तिमीलाई माया गर्छु","romanized":"Ma timilai maya garchhu","region":"Nepal / Indo-Aryan"},
  {"id":63,"language":"Sinhala","native":"මම ඔයාට ආදරෙයි","romanized":"Mama oyāṭa ādareyi","region":"Sri Lanka / Indo-Aryan"},
  {"id":64,"language":"Burmese","native":"မင်းကိုချစ်တယ်","romanized":"Min ko chit de","region":"Myanmar / Sino-Tibetan"},
  {"id":65,"language":"Khmer","native":"ខ្ញុំស្រឡាញ់អ្នក","romanized":"Khnhom sralanh anak","region":"Cambodia / Austroasiatic"},
  {"id":66,"language":"Lao","native":"ຂ້ອຍຮັກເຈົ້າ","romanized":"Khoi hak chao","region":"Laos / Kra-Dai"},
  {"id":67,"language":"Tibetan","native":"ང་ཁྱེད་རང་ལ་དགའ་པོ་ཡོད།","romanized":"Nga khyed rang la dga' po yod","region":"Tibet / Sino-Tibetan"},
  {"id":68,"language":"Amharic","native":"እወድሻለሁ","romanized":"Iwedishalehu","region":"Ethiopia / Semitic"},
  {"id":69,"language":"Yoruba","native":"Mo nifẹ rẹ","romanized":"Moh nee-feh reh","region":"Nigeria / Niger-Congo"},
  {"id":70,"language":"Igbo","native":"A hụrụ m gị n'anya","romanized":"Ah hoo-roo m gee n-ahn-yah","region":"Nigeria / Niger-Congo"},
  {"id":71,"language":"Hausa","native":"Ina son ki","romanized":"Ee-nah sohn kee","region":"West Africa / Afroasiatic"},
  {"id":72,"language":"Zulu","native":"Ngiyakuthanda","romanized":"Ngee-yah-koo-tahn-dah","region":"South Africa / Niger-Congo"},
  {"id":73,"language":"Xhosa","native":"Ndiyakuthanda","romanized":"Ndee-yah-koo-tahn-dah","region":"South Africa / Niger-Congo"},
  {"id":74,"language":"Afrikaans","native":"Ek het jou lief","romanized":"Ek het yo leef","region":"South Africa / Germanic"},
  {"id":75,"language":"Malagasy","native":"Tiako ianao","romanized":"Tee-ah-koo ee-ah-now","region":"Madagascar / Austronesian"},
  {"id":76,"language":"Somali","native":"Waan ku jecelahay","romanized":"Wahn koo jeh-cheh-lah-hai","region":"Somalia / Cushitic"},
  {"id":77,"language":"Kurdish","native":"Ez hej te dikim","romanized":"Ez hezh teh dih-kim","region":"Kurdistan / Indo-Iranian"},
  {"id":78,"language":"Pashto","native":"زه ستا سره مینه لرم","romanized":"Za sta sara meena laram","region":"Afghanistan / Indo-Iranian"},
  {"id":79,"language":"Hawaiian","native":"Aloha au iā ʻoe","romanized":"Ah-loh-hah ow ee-ah oy","region":"Hawaii / Austronesian"},
  {"id":80,"language":"Maori","native":"Aroha ahau ki a koe","romanized":"Ah-roh-hah ah-how kee ah koy","region":"New Zealand / Austronesian"},
  {"id":81,"language":"Samoan","native":"Ou te alofa ia te oe","romanized":"Oh teh ah-loh-fah ee-ah teh oy","region":"Samoa / Austronesian"},
  {"id":82,"language":"Fijian","native":"Au domoni iko","romanized":"Ow doh-moh-nee ee-koh","region":"Fiji / Austronesian"},
  {"id":83,"language":"Tahitian","native":"Ua here vau ia oe","romanized":"Oo-ah heh-reh vow ee-ah oy","region":"Tahiti / Austronesian"},
  {"id":84,"language":"Latin","native":"Te amo","romanized":"Teh ah-moh","region":"Ancient Rome / Italic"},
  {"id":85,"language":"Esperanto","native":"Mi amas vin","romanized":"Mee ah-mahs veen","region":"International Auxiliary"},
  {"id":86,"language":"Basque","native":"Maite zaitut","romanized":"My-teh zy-toot","region":"Basque Country / Isolate"},
  {"id":87,"language":"Catalan","native":"T'estimo","romanized":"Tes-tee-moo","region":"Catalonia / Romance"},
  {"id":88,"language":"Galician","native":"Ámote","romanized":"Ah-moh-teh","region":"Galicia / Romance"},
  {"id":89,"language":"Maltese","native":"Inħobbok","romanized":"In-hob-bok","region":"Malta / Semitic"},
  {"id":90,"language":"Luxembourgish","native":"Ech hunn dech gär","romanized":"Esh hoon desh gehr","region":"Luxembourg / Germanic"},
  {"id":91,"language":"Yiddish","native":"איך האָב דיך ליב","romanized":"Ikh hob dikh lib","region":"Ashkenazi Jewish / Germanic"},
  {"id":92,"language":"Belarusian","native":"Я цябе кахаю","romanized":"Ya tsyabye kakhayu","region":"Belarus / Slavic"},
  {"id":93,"language":"Corsican","native":"Ti tengu caru","romanized":"Tee ten-goo kah-roo","region":"Corsica / Romance"},
  {"id":94,"language":"Javanese","native":"Aku tresna sampeyan","romanized":"Ah-koo tres-nah sahm-peh-yahn","region":"Java / Austronesian"},
  {"id":95,"language":"Sundanese","native":"Abdi bogoh ka anjeun","romanized":"Ahb-dee boh-goh kah ahn-jeun","region":"Java / Austronesian"},
  {"id":96,"language":"Cebuano","native":"Gihigugma tika","romanized":"Gee-hee-goog-mah tee-kah","region":"Philippines / Austronesian"},
  {"id":97,"language":"Cantonese","native":"我愛你","romanized":"Ngóh oi néih","region":"Hong Kong / Sinitic"},
  {"id":98,"language":"Sanskrit","native":"त्वयि स्निह्यामि","romanized":"Tvayi snihyāmi","region":"Ancient India / Indo-Aryan"},
  {"id":99,"language":"Haitian Creole","native":"Mwen renmen ou","romanized":"Mwen ren-men oo","region":"Haiti / French Creole"},
  {"id":100,"language":"Klingon","native":"qamuSHa'","romanized":"qah-moosh-HAH","region":"Pop Culture / Star Trek"}
];

const ROMANTIC_QUOTES = [
  "\"In all the world, there is no heart for me like yours. In all the world, there is no love for you like mine.\" — Maya Angelou",
  "\"I love you not only for what you are, but for what I am when I am with you.\" — Roy Croft",
  "\"Whatever our souls are made of, his and mine are the same.\" — Emily Brontë",
  "\"If I had a flower for every time I thought of you... I could walk through my garden forever.\" — Alfred Tennyson",
  "\"To love and be loved is to feel the sun from both sides.\" — David Viscott"
];

// State variables
let currentIndex = 0;
let isPlaying = true;
let timer = null;
let filteredLanguages = [...LANGUAGES];

// Background Stars Generator
function createBackgroundStars() {
  const container = document.getElementById("stars");
  for (let i = 0; i < 60; i++) {
    const star = document.createElement("div");
    star.className = "star";
    star.style.left = `${Math.random() * 100}vw`;
    star.style.top = `${Math.random() * 100}vh`;
    const size = Math.random() * 3 + 1;
    star.style.width = `${size}px`;
    star.style.height = `${size}px`;
    star.style.animationDelay = `${Math.random() * 4}s`;
    star.style.animationDuration = `${Math.random() * 3 + 2}s`;
    container.appendChild(star);
  }
}

// UI Elements
const nativeTextEl = document.getElementById("nativeText");
const romanizedTextEl = document.getElementById("romanizedText");
const langMetaEl = document.getElementById("langMeta");
const langBadgeEl = document.getElementById("langBadge");
const playBtn = document.getElementById("playBtn");
const prevBtn = document.getElementById("prevBtn");
const nextBtn = document.getElementById("nextBtn");
const randBtn = document.getElementById("randBtn");
const quoteBtn = document.getElementById("quoteBtn");
const copyBtn = document.getElementById("copyBtn");
const searchInput = document.getElementById("searchInput");
const languagesListEl = document.getElementById("languagesList");
const toast = document.getElementById("toast");

function showToast(msg) {
  toast.innerText = msg;
  toast.classList.add("show");
  setTimeout(() => toast.classList.remove("show"), 2200);
}

function updateShowcase(index) {
  const item = LANGUAGES[index];
  if (!item) return;

  nativeTextEl.innerText = `"${item.native}"`;
  romanizedTextEl.innerText = `Pronunciation: ${item.romanized}`;
  langMetaEl.innerText = `${item.language} • ${item.region}`;
  langBadgeEl.innerText = `#${item.id} of 100`;

  // Highlight list item
  document.querySelectorAll(".lang-item").forEach(el => el.classList.remove("active"));
  const activeItem = document.getElementById(`lang-item-${item.id}`);
  if (activeItem) {
    activeItem.classList.add("active");
    activeItem.scrollIntoView({ block: "nearest", behavior: "smooth" });
  }
}

function renderLanguagesList(list) {
  languagesListEl.innerHTML = "";
  list.forEach(item => {
    const div = document.createElement("div");
    div.className = "lang-item";
    div.id = `lang-item-${item.id}`;
    if (item.id === LANGUAGES[currentIndex].id) div.classList.add("active");
    div.innerHTML = `<span>${item.id}. <strong>${item.language}</strong></span><span>${item.native}</span>`;
    div.addEventListener("click", () => {
      currentIndex = LANGUAGES.findIndex(l => l.id === item.id);
      updateShowcase(currentIndex);
    });
    languagesListEl.appendChild(div);
  });
}

function nextLanguage() {
  currentIndex = (currentIndex + 1) % LANGUAGES.length;
  updateShowcase(currentIndex);
}

function prevLanguage() {
  currentIndex = (currentIndex - 1 + LANGUAGES.length) % LANGUAGES.length;
  updateShowcase(currentIndex);
}

function startSlideshow() {
  if (timer) clearInterval(timer);
  timer = setInterval(() => {
    if (isPlaying) nextLanguage();
  }, 2200);
}

// ---------------- CANVAS ANIMATION ----------------
const canvas = document.getElementById("bouquetCanvas");
const ctx = canvas.getContext("2d");
let particles = [];
let heartPulse = 1.0;
let heartDir = 0.015;

function drawHeart(cx, cy, scale, color, fill = true) {
  ctx.save();
  ctx.beginPath();
  for (let t = 0; t <= Math.PI * 2; t += 0.08) {
    const x = cx + scale * 16 * Math.pow(Math.sin(t), 3);
    const y = cy - scale * (13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t));
    if (t === 0) ctx.moveTo(x, y);
    else ctx.lineTo(x, y);
  }
  ctx.closePath();
  if (fill) {
    ctx.fillStyle = color;
    ctx.fill();
  } else {
    ctx.strokeStyle = color;
    ctx.lineWidth = 2;
    ctx.stroke();
  }
  ctx.restore();
}

function drawRose(cx, cy, radius, primary, highlight, shadow) {
  ctx.save();
  const layers = [
    { r: radius, c: shadow },
    { r: radius * 0.85, c: primary },
    { r: radius * 0.65, c: highlight },
    { r: radius * 0.45, c: primary },
    { r: radius * 0.25, c: highlight }
  ];
  layers.forEach(l => {
    ctx.beginPath();
    ctx.arc(cx, cy, l.r, 0, Math.PI * 2);
    ctx.fillStyle = l.c;
    ctx.fill();
    ctx.strokeStyle = shadow;
    ctx.lineWidth = 1.2;
    ctx.stroke();
  });
  ctx.beginPath();
  ctx.arc(cx, cy, radius * 0.1, 0, Math.PI * 2);
  ctx.fillStyle = "#fff";
  ctx.fill();
  ctx.restore();
}

function drawBouquet() {
  const w = canvas.width;
  const h = canvas.height;
  ctx.clearRect(0, 0, w, h);

  const cx = w / 2;
  const cy = h - 110;

  // Stems
  ctx.strokeStyle = "#2e7d32";
  ctx.lineWidth = 3.5;
  [-70, -35, 0, 35, 70].forEach(ox => {
    ctx.beginPath();
    ctx.moveTo(cx + ox, cy - 120);
    ctx.lineTo(cx + ox * 0.25, cy + 30);
    ctx.stroke();
  });

  // Green Leaves
  [
    [-110, cy - 90, 45, -0.6],
    [110, cy - 90, 45, 0.6],
    [-80, cy - 150, 40, -0.4],
    [80, cy - 150, 40, 0.4],
    [0, cy - 190, 35, 0]
  ].forEach(([lx, ly, len, rot]) => {
    ctx.save();
    ctx.translate(cx + lx, ly);
    ctx.rotate(rot);
    ctx.beginPath();
    ctx.ellipse(0, 0, len, len * 0.4, 0, 0, Math.PI * 2);
    ctx.fillStyle = "#388e3c";
    ctx.fill();
    ctx.strokeStyle = "#81c784";
    ctx.lineWidth = 1.5;
    ctx.stroke();
    ctx.restore();
  });

  // Baby's breath
  for (let i = 0; i < 24; i++) {
    const bx = cx + Math.sin(i * 1.5) * 110;
    const by = cy - 120 + Math.cos(i * 2.1) * 80;
    ctx.beginPath();
    ctx.arc(bx, by, 3, 0, Math.PI * 2);
    ctx.fillStyle = i % 2 === 0 ? "#ffffff" : "#f8bbd0";
    ctx.fill();
  }

  // Wrapping Paper Cone
  ctx.save();
  ctx.beginPath();
  ctx.moveTo(cx - 130, cy - 100);
  ctx.lineTo(cx + 130, cy - 100);
  ctx.lineTo(cx + 35, cy + 60);
  ctx.lineTo(cx - 35, cy + 60);
  ctx.closePath();
  ctx.fillStyle = "#e91e63";
  ctx.fill();
  ctx.strokeStyle = "#ff80ab";
  ctx.lineWidth = 2;
  ctx.stroke();

  // Paper diagonal folds
  ctx.beginPath();
  ctx.moveTo(cx - 130, cy - 100);
  ctx.lineTo(cx, cy + 60);
  ctx.lineTo(cx + 130, cy - 100);
  ctx.strokeStyle = "#c2185b";
  ctx.stroke();
  ctx.restore();

  // Silk Ribbon & Bow
  const ribY = cy + 10;
  ctx.strokeStyle = "#ffd700";
  ctx.lineWidth = 5;
  ctx.beginPath();
  ctx.moveTo(cx - 10, ribY);
  ctx.quadraticCurveTo(cx - 40, ribY + 30, cx - 45, ribY + 50);
  ctx.moveTo(cx + 10, ribY);
  ctx.quadraticCurveTo(cx + 40, ribY + 30, cx + 45, ribY + 50);
  ctx.stroke();

  // Bow Loops
  ctx.fillStyle = "#ffd700";
  ctx.beginPath();
  ctx.ellipse(cx - 28, ribY, 22, 12, -0.2, 0, Math.PI * 2);
  ctx.ellipse(cx + 28, ribY, 22, 12, 0.2, 0, Math.PI * 2);
  ctx.fill();
  ctx.beginPath();
  ctx.arc(cx, ribY, 9, 0, Math.PI * 2);
  ctx.fillStyle = "#fff3b0";
  ctx.fill();

  // Blooming Flower Bouquet
  drawRose(cx, cy - 110, 36, "#e91e63", "#ff80ab", "#880e4f");
  drawRose(cx - 65, cy - 115, 30, "#d81b60", "#ff4081", "#4a001a");
  drawRose(cx + 65, cy - 115, 30, "#c2185b", "#f06292", "#5c0022");
  drawRose(cx - 35, cy - 165, 28, "#ff5252", "#ff8a80", "#b71c1c");
  drawRose(cx + 35, cy - 165, 28, "#ff4081", "#ff80ab", "#880e4f");
  drawRose(cx, cy - 200, 26, "#ff1744", "#ff80ab", "#880e4f");

  // Top Floating Animated Love Heart
  const heartY = cy - 275;
  heartPulse += heartDir;
  if (heartPulse > 1.25 || heartPulse < 0.95) heartDir = -heartDir;

  drawHeart(cx, heartY, 2.2 * heartPulse, "rgba(255, 42, 109, 0.15)");
  drawHeart(cx, heartY, 1.7 * heartPulse, "rgba(255, 42, 109, 0.35)");
  drawHeart(cx, heartY, 1.2 * heartPulse, "#ff1744");
  drawHeart(cx, heartY, 0.7 * heartPulse, "#ffffff");

  // Particle updates
  if (Math.random() < 0.3) {
    particles.push({
      x: cx + (Math.random() - 0.5) * 80,
      y: heartY + 30,
      vx: (Math.random() - 0.5) * 1.5,
      vy: -Math.random() * 2 - 1,
      size: Math.random() * 6 + 4,
      color: ["#ff4081", "#ff80ab", "#ffd700", "#ea80fc", "#fff"][Math.floor(Math.random() * 5)],
      life: 1.0
    });
  }

  particles.forEach((p, idx) => {
    p.x += p.vx;
    p.y += p.vy;
    p.life -= 0.015;
    if (p.life <= 0) {
      particles.splice(idx, 1);
      return;
    }
    drawHeart(p.x, p.y, (p.size / 15) * p.life, p.color);
  });

  requestAnimationFrame(drawBouquet);
}

// Canvas click interaction
canvas.addEventListener("click", e => {
  const rect = canvas.getBoundingClientRect();
  const x = e.clientX - rect.left;
  const y = e.clientY - rect.top;
  for (let i = 0; i < 8; i++) {
    particles.push({
      x: x + (Math.random() - 0.5) * 30,
      y: y + (Math.random() - 0.5) * 30,
      vx: (Math.random() - 0.5) * 3,
      vy: -Math.random() * 3 - 2,
      size: Math.random() * 8 + 6,
      color: ["#ff4081", "#ff80ab", "#ffd700", "#ff1744", "#ea80fc"][Math.floor(Math.random() * 5)],
      life: 1.0
    });
  }
});

// Event Listeners
playBtn.addEventListener("click", () => {
  isPlaying = !isPlaying;
  playBtn.innerText = isPlaying ? "⏸ Pause" : "▶ Play";
});
nextBtn.addEventListener("click", nextLanguage);
prevBtn.addEventListener("click", prevLanguage);
randBtn.addEventListener("click", () => {
  currentIndex = Math.floor(Math.random() * LANGUAGES.length);
  updateShowcase(currentIndex);
});

quoteBtn.addEventListener("click", () => {
  const quote = ROMANTIC_QUOTES[Math.floor(Math.random() * ROMANTIC_QUOTES.length)];
  alert(`💌 Words of Love:\n\n${quote}`);
});

copyBtn.addEventListener("click", () => {
  const item = LANGUAGES[currentIndex];
  const text = `${item.language}: ${item.native} (${item.romanized})`;
  navigator.clipboard.writeText(text).then(() => {
    showToast(`Copied "${item.native}" to clipboard! 💖`);
  });
});

searchInput.addEventListener("input", e => {
  const q = e.target.value.toLowerCase().trim();
  filteredLanguages = LANGUAGES.filter(l =>
    l.language.toLowerCase().includes(q) ||
    l.region.toLowerCase().includes(q) ||
    l.native.toLowerCase().includes(q) ||
    l.romanized.toLowerCase().includes(q)
  );
  renderLanguagesList(filteredLanguages);
});

// Keyboard shortcuts
window.addEventListener("keydown", e => {
  if (e.target.tagName === "INPUT") return;
  if (e.code === "Space") {
    e.preventDefault();
    nextLanguage();
  } else if (e.code === "ArrowRight") {
    nextLanguage();
  } else if (e.code === "ArrowLeft") {
    prevLanguage();
  } else if (e.key === "p" || e.key === "P") {
    isPlaying = !isPlaying;
    playBtn.innerText = isPlaying ? "⏸ Pause" : "▶ Play";
  }
});

// Initialization
createBackgroundStars();
renderLanguagesList(LANGUAGES);
updateShowcase(0);
startSlideshow();
drawBouquet();
