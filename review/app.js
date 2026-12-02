const SECTIONS = {
  line: "對話",
  quote: "句子",
  paragraph: "段落",
  vocab: "單字",
  anatomy: "構造",
  term: "病名",
  sentence: "例句",
  report: "報告用字",
  root: "字根",
};

const SECTION_ORDER = Object.keys(SECTIONS);

const BLURB = {
  conversation: "日常會說的英文",
  wisdom: "短句，記住意思就好",
  medical: "病名、例句、字根",
  stories: "一小段故事",
};

const EMOJI = {
  conversation: "💬",
  wisdom: "✨",
  medical: "🩺",
  stories: "📖",
};

const KNOWN_KEY = "oliver-review-known-v1";
const QUIZ_KEY = "oliver-review-quiz-v1";

const state = {
  categories: [],
  items: [],
  known: {},
  search: "",
  ready: false,
  error: "",
};

const quiz = {
  ready: false,
  category: "all",
  unknownOnly: false,
  queue: [],
  index: 0,
  revealed: false,
};

const app = document.querySelector("#app");
let lastHash = null;

function el(tag, attrs = {}, ...children) {
  const node = document.createElement(tag);
  for (const [key, value] of Object.entries(attrs)) {
    if (value == null || value === false) continue;
    if (key === "class") node.className = value;
    else if (key === "text") node.textContent = value;
    else if (key.startsWith("on") && typeof value === "function") {
      node.addEventListener(key.slice(2), value);
    } else node.setAttribute(key, value);
  }
  for (const child of children) {
    if (child == null || child === false) continue;
    node.append(child.nodeType ? child : document.createTextNode(String(child)));
  }
  return node;
}

function loadKnown() {
  try {
    const parsed = JSON.parse(localStorage.getItem(KNOWN_KEY) || "{}");
    return parsed && typeof parsed === "object" ? parsed : {};
  } catch {
    return {};
  }
}

function saveKnown() {
  localStorage.setItem(KNOWN_KEY, JSON.stringify(state.known));
}

function setKnown(id, yes) {
  if (yes) state.known[id] = true;
  else delete state.known[id];
  saveKnown();
}

function loadQuizPrefs() {
  try {
    const parsed = JSON.parse(localStorage.getItem(QUIZ_KEY) || "{}");
    if (parsed && typeof parsed === "object") {
      if (typeof parsed.category === "string") quiz.category = parsed.category;
      if (typeof parsed.unknownOnly === "boolean") quiz.unknownOnly = parsed.unknownOnly;
    }
  } catch {
    /* keep defaults */
  }
}

function saveQuizPrefs() {
  localStorage.setItem(
    QUIZ_KEY,
    JSON.stringify({ category: quiz.category, unknownOnly: quiz.unknownOnly })
  );
}

function progress(items) {
  const known = items.reduce((sum, item) => sum + (state.known[item.id] ? 1 : 0), 0);
  return { known, total: items.length };
}

function displayDate(date) {
  if (date.endsWith("-evening")) return `${date.slice(0, 10)} 晚上`;
  return date;
}

function dateKey(date) {
  if (date.endsWith("-evening")) return `${date.slice(0, 10)}b`;
  return `${date.slice(0, 10)}a${date.slice(10)}`;
}

function groupedDates(items) {
  const groups = new Map();
  for (const item of items) {
    if (!groups.has(item.date)) groups.set(item.date, []);
    groups.get(item.date).push(item);
  }
  return [...groups.entries()].sort((a, b) => dateKey(b[0]).localeCompare(dateKey(a[0])));
}

let activeAudio = null;

function stopAudio() {
  if (activeAudio) {
    activeAudio.pause();
    activeAudio.src = "";
    activeAudio = null;
  }
  if (window.speechSynthesis) speechSynthesis.cancel();
}

function pickVoice() {
  if (!window.speechSynthesis) return null;
  const voices = speechSynthesis.getVoices();
  const english = (voice) => /^en([-_]|$)/i.test(voice.lang || "");
  const named = (pattern) => voices.find((voice) => english(voice) && pattern.test(voice.name || ""));
  const samantha = named(/samantha/i);
  if (samantha) return samantha;
  const google = named(/google us english/i);
  if (google) return google;
  const jenny = named(/jenny|aria/i);
  if (jenny) return jenny;
  const female = voices.find(
    (voice) => /^en-US/i.test(voice.lang || "") && /female|samantha|sara|nancy|michelle|ava|allison/i.test(voice.name || "")
  );
  return female || null;
}

function speak(text) {
  if (!text) return;
  if (!window.speechSynthesis || typeof SpeechSynthesisUtterance !== "function") {
    toast("這台裝置沒有英文朗讀");
    return;
  }
  const voice = pickVoice();
  if (!voice) {
    toast("找不到自然的英文女聲");
    return;
  }
  const utter = new SpeechSynthesisUtterance(text);
  utter.lang = voice.lang || "en-US";
  utter.rate = 0.9;
  utter.voice = voice;
  speechSynthesis.cancel();
  speechSynthesis.speak(utter);
}

function playItem(item) {
  const text = item.speak || item.en;
  stopAudio();
  if (!item.audio) {
    speak(text);
    return;
  }
  const audio = new Audio(`audio/${item.audio}.mp3`);
  activeAudio = audio;
  let fellBack = false;
  const fallback = () => {
    if (fellBack || activeAudio !== audio) return;
    fellBack = true;
    speak(text);
  };
  audio.addEventListener("error", fallback);
  audio.play().catch(fallback);
}

function toast(message) {
  document.querySelector(".toast")?.remove();
  const node = el("div", { class: "toast", role: "status", text: message });
  document.body.append(node);
  setTimeout(() => node.remove(), 2400);
}

function playButton(item) {
  return el("button", {
    type: "button",
    class: "play",
    "aria-label": "播放英文",
    text: "▶",
    onclick: (event) => {
      event.stopPropagation();
      playItem(item);
    },
  });
}

function knownButton(item, labelKnown = "取消已熟", labelNew = "標成已熟") {
  const marked = Boolean(state.known[item.id]);
  return el("button", {
    type: "button",
    class: marked ? "solid" : "ghost",
    text: marked ? labelKnown : labelNew,
    onclick: (event) => {
      event.stopPropagation();
      setKnown(item.id, !marked);
      render();
    },
  });
}

function noteBlock(item) {
  if (!item.note) return null;
  const label = item.category === "wisdom" ? "出處" : "筆記";
  return el("p", { class: "note" }, el("b", { text: label }), "　", item.note);
}

function itemCard(item) {
  return el(
    "article",
    { class: state.known[item.id] ? "card is-known" : "card" },
    el("p", { class: "kicker", text: SECTIONS[item.section] || "" }),
    el("p", { class: "zh", text: item.zh }),
    el("div", { class: "en-row" }, playButton(item), el("p", { class: "en", text: item.en })),
    noteBlock(item),
    el("div", { class: "actions" }, knownButton(item))
  );
}

function bar(known, total) {
  const width = total ? Math.round((known / total) * 100) : 0;
  const track = el("div", { class: "bar", role: "img", "aria-label": `已熟 ${known} / ${total}` });
  track.append(el("span", { style: `width:${width}%` }));
  return track;
}

function route() {
  const raw = (location.hash || "#/").replace(/^#/, "");
  const path = raw.split("?")[0];
  return path.split("/").filter(Boolean);
}

function setTab() {
  const parts = route();
  const tab = parts[0] === "search" || parts[0] === "quiz" ? parts[0] : "home";
  for (const link of document.querySelectorAll(".tabbar a")) {
    if (link.dataset.tab === tab) link.setAttribute("aria-current", "page");
    else link.removeAttribute("aria-current");
  }
}

function categoryById(id) {
  return state.categories.find((category) => category.id === id);
}

function renderHome() {
  const all = progress(state.items);
  const cards = state.categories.map((category) => {
    const stats = progress(category.items);
    return el(
      "a",
      { class: "cat", href: `#/cat/${category.id}` },
      el("span", { class: "emoji", text: EMOJI[category.id] || "📝", "aria-hidden": "true" }),
      el(
        "div",
        { class: "cat-body" },
        el("strong", { text: category.zh }),
        el("span", { class: "muted", text: BLURB[category.id] || "" }),
        el("span", { class: "muted", text: `已熟 ${stats.known} / ${stats.total}` }),
        bar(stats.known, stats.total)
      )
    );
  });
  app.replaceChildren(
    el("p", { class: "sub", text: `全部已熟 ${all.known} / ${all.total}` }),
    el("div", { class: "stack" }, ...cards)
  );
}

function renderCategory(id) {
  const category = categoryById(id);
  if (!category) {
    app.replaceChildren(el("p", { class: "empty", text: "找不到這個分類。" }));
    return;
  }
  const dates = groupedDates(category.items).map(([date, items]) => {
    const stats = progress(items);
    const heading = items.find((item) => item.heading)?.heading;
    const link = el(
      "a",
      { class: "date-link", href: `#/cat/${category.id}/${encodeURIComponent(date)}` },
      el(
        "span",
        { class: "date-main" },
        el("strong", { text: displayDate(date) }),
        heading ? el("span", { class: "muted", text: heading }) : null
      ),
      el("small", { text: `已熟 ${stats.known} / ${stats.total}` })
    );
    return link;
  });
  app.replaceChildren(
    el("a", { class: "back", href: "#/", text: "‹ 首頁" }),
    el("h2", { text: category.zh }),
    el("p", { class: "sub", text: "新的在上面。" }),
    el("div", { class: "stack" }, ...dates)
  );
}

function renderDate(id, date) {
  const category = categoryById(id);
  const items = category ? category.items.filter((item) => item.date === date) : [];
  if (!category || !items.length) {
    app.replaceChildren(el("p", { class: "empty", text: "這一天沒有內容。" }));
    return;
  }
  const heading = items.find((item) => item.heading)?.heading || "";
  const blocks = [];
  const used = new Set(items.map((item) => item.section));
  const order = SECTION_ORDER.filter((section) => used.has(section));
  for (const section of order) {
    const group = items.filter((item) => item.section === section).sort((a, b) => a.ord - b.ord);
    blocks.push(el("h3", { class: "section-label", text: SECTIONS[section] || section }));
    blocks.push(...group.map(itemCard));
  }
  app.replaceChildren(
    el("a", { class: "back", href: `#/cat/${category.id}`, text: `‹ ${category.zh}` }),
    el("h2", { text: displayDate(date) }),
    heading ? el("p", { class: "sub", text: heading }) : null,
    ...blocks
  );
}

function matches(item, query) {
  const haystack = `${item.en}\n${item.zh}\n${item.note || ""}\n${item.heading || ""}`.toLowerCase();
  return haystack.includes(query);
}

function fillSearchResults(results, query) {
  results.replaceChildren();
  if (!query) {
    results.append(el("p", { class: "empty", text: "可以找句子、病名，或中文意思。" }));
    return;
  }
  const found = state.items.filter((item) => matches(item, query));
  const shown = found.slice(0, 40);
  results.append(el("p", { class: "result-meta", text: found.length ? `找到 ${found.length} 筆` : "沒有找到。" }));
  if (found.length > shown.length) {
    results.append(el("p", { class: "result-meta", text: "先顯示前 40 筆，再加幾個字會更準。" }));
  }
  const categoryName = Object.fromEntries(state.categories.map((category) => [category.id, category.zh]));
  for (const item of shown) {
    const card = itemCard(item);
    card.prepend(el("p", { class: "kicker", text: `${categoryName[item.category] || ""} · ${displayDate(item.date)}` }));
    results.append(card);
  }
}

function renderSearch() {
  const input = el("input", {
    type: "search",
    enterkeyhint: "search",
    placeholder: "輸入英文或中文",
    "aria-label": "搜尋英文或中文",
    value: state.search,
  });
  const results = el("div");
  input.addEventListener("input", () => {
    state.search = input.value;
    fillSearchResults(results, state.search.trim().toLowerCase());
  });
  fillSearchResults(results, state.search.trim().toLowerCase());
  app.replaceChildren(el("h2", { text: "搜尋" }), el("div", { class: "filters" }, input), results);
}

function quizPool() {
  let pool = state.items;
  if (quiz.category !== "all") pool = pool.filter((item) => item.category === quiz.category);
  if (quiz.unknownOnly) pool = pool.filter((item) => !state.known[item.id]);
  return pool;
}

function shuffle(list) {
  const copy = list.slice();
  for (let index = copy.length - 1; index > 0; index -= 1) {
    const swap = Math.floor(Math.random() * (index + 1));
    [copy[index], copy[swap]] = [copy[swap], copy[index]];
  }
  return copy;
}

function rebuildQueue() {
  quiz.queue = shuffle(quizPool());
  quiz.index = 0;
  quiz.revealed = false;
}

function renderQuiz() {
  if (!quiz.ready) {
    loadQuizPrefs();
    rebuildQueue();
    quiz.ready = true;
  }
  const select = el(
    "select",
    {
      "aria-label": "抽考分類",
      onchange: (event) => {
        quiz.category = event.target.value;
        saveQuizPrefs();
        rebuildQueue();
        render();
      },
    },
    el("option", { value: "all", text: "全部分類" }),
    ...state.categories.map((category) =>
      el("option", { value: category.id, text: category.zh, selected: quiz.category === category.id ? "selected" : null })
    )
  );
  if (quiz.category === "all") select.value = "all";
  const checkbox = el("input", { type: "checkbox", id: "unknown-only" });
  checkbox.checked = quiz.unknownOnly;
  checkbox.addEventListener("change", () => {
    quiz.unknownOnly = checkbox.checked;
    saveQuizPrefs();
    rebuildQueue();
    render();
  });
  const filters = el(
    "div",
    { class: "filters" },
    select,
    el("label", { class: "check" }, checkbox, "只看還沒熟的")
  );
  const header = [
    el("h2", { text: "隨機抽考" }),
    el("p", { class: "sub", text: "先看中文，點一下再看英文。" }),
    filters,
  ];
  const current = quiz.queue[quiz.index];
  if (!quiz.queue.length) {
    app.replaceChildren(
      ...header,
      el("div", { class: "panel card" }, el("p", { class: "zh", text: "這個範圍沒有可抽的句子。" }), el("p", { class: "muted", text: "也許都標成已熟了。可以把上面的條件放寬。" }))
    );
    return;
  }
  if (!current) {
    app.replaceChildren(
      ...header,
      el(
        "div",
        { class: "panel card" },
        el("p", { class: "zh", text: "這輪看完了。" }),
        el("div", { class: "actions" }, el("button", {
          type: "button",
          class: "solid",
          text: "再抽一輪",
          onclick: () => {
            rebuildQueue();
            render();
          },
        }))
      )
    );
    return;
  }
  const categoryName = state.categories.find((category) => category.id === current.category)?.zh || "";
  const face = el(
    "article",
    {
      class: current && state.known[current.id] ? "card quiz-card is-known" : "card quiz-card",
      onclick: () => {
        if (!quiz.revealed) {
          quiz.revealed = true;
          render();
        }
      },
    },
    el("p", { class: "kicker", text: `${categoryName} · ${displayDate(current.date)} · ${quiz.index + 1} / ${quiz.queue.length}` }),
    el("p", { class: "zh", text: current.zh })
  );
  if (!quiz.revealed) {
    face.append(el("p", { class: "tap-hint", text: "點一下看英文" }));
  } else {
    face.append(
      el("div", { class: "en-row" }, playButton(current), el("p", { class: "en", text: current.en })),
      noteBlock(current)
    );
  }
  const actions = el(
    "div",
    { class: "actions" },
    knownButton(current, "取消已熟", "已熟"),
    el("button", {
      type: "button",
      class: "ghost",
      text: "下一題",
      onclick: () => {
        quiz.revealed = false;
        quiz.index += 1;
        render();
      },
    })
  );
  app.replaceChildren(...header, face, actions);
}

function render() {
  stopAudio();
  setTab();
  const parts = route();
  if (!state.ready) {
    app.replaceChildren(el("p", { class: "loading", text: state.error || "正在把課文讀進來…" }));
    return;
  }
  if (parts[0] === "search") renderSearch();
  else if (parts[0] === "quiz") renderQuiz();
  else if (parts[0] === "cat" && parts[1] && parts[2]) renderDate(parts[1], decodeURIComponent(parts[2]));
  else if (parts[0] === "cat" && parts[1]) renderCategory(parts[1]);
  else renderHome();
  if (location.hash !== lastHash) {
    lastHash = location.hash;
    window.scrollTo(0, 0);
  }
}

async function load() {
  try {
    const indexResponse = await fetch("data/index.json");
    if (!indexResponse.ok) throw new Error("index");
    const index = await indexResponse.json();
    const packs = await Promise.all(
      index.categories.map(async (category) => {
        const response = await fetch(`data/${category.file}`);
        if (!response.ok) throw new Error(category.file);
        return response.json();
      })
    );
    state.categories = packs.map((pack) => ({ id: pack.id, zh: pack.zh, items: pack.items || [] }));
    state.items = state.categories.flatMap((category) => category.items);
    state.known = loadKnown();
    state.ready = true;
    state.error = "";
  } catch {
    state.error = "課文沒有載入成功，請再試一次。";
  }
  render();
}

window.addEventListener("hashchange", render);
if (window.speechSynthesis) {
  speechSynthesis.addEventListener("voiceschanged", () => speechSynthesis.getVoices());
}
if ("serviceWorker" in navigator) {
  navigator.serviceWorker.register("sw.js").catch(() => {});
}
load();
