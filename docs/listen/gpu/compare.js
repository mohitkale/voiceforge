'use strict'
const el = id => document.getElementById(id)
const sample = el('sample'), model = el('model'), pair = el('pair')
const prompts = {
  joy: 'Celebration', hi: 'Tomorrow morning', formal: 'Tea or coffee',
  casual: 'Missed the local', easy: 'Simpler celebration', mix: 'Meeting link',
  birch: 'Birch canoe', train: 'The train is here', won: 'We won',
  delivery: 'Blue package', past: 'Past tense', 'past-hint': 'Past tense · phonetic hint',
  raw: 'Price in digits · first render', spoken: 'Spelled-out price',
  'joy-guided': 'Celebration · cheerful', 'hi-guided': 'Tomorrow · surprise',
  'casual-guided': 'Missed the local · warm', 'train-guided': 'Train · surprise',
  'won-guided': 'We won · cheerful', 'delivery-guided': 'Blue package · warm'
}
const devices = ['Colab T4', 'Hostinger RTX 5090']
let rows, players = [], generation = 0, playingPair = false
const rtf = r => r.runtime / r.seconds
const fmt = n => n.toFixed(2)
const median = a => {
  const s = [...a].sort((x, y) => x - y)
  return (s[Math.floor(s.length/2)] + s[Math.floor((s.length-1)/2)]) / 2
}
function medianSpeed(set) { return median(set.map(rtf)) }
function metrics(set, lang) {
  const items = set.filter(r => r.language === lang)
  const sources = [items.map(r => r.t4), items]
  const error = name => group => fmt(100 * group.reduce((s,r) => s+r.error[name],0) / group.length) + '%'
  const columns = [
    ['Median RTF', g => fmt(medianSpeed(g))],
    [lang === 'en' ? 'Word error' : 'Character error', error(lang === 'en' ? 'base.en' : 'large-v3-turbo')],
    ['Speaker cosine', g => median(g.map(r => r.cosine)).toFixed(3)],
    ['Longest gap', g => fmt(Math.max(0, ...g.flatMap(r => r.gaps_ms)) / 1000)+' s']
  ]
  if (lang === 'hi') columns.splice(2, 0, ['Error · small',error('small')])
  const table = document.createElement('table')
  table.createCaption().textContent = (lang === 'en' ? 'English' : 'Hindi')+' · '+items.length+' lines'
  table.createTHead().insertRow().innerHTML = '<th scope="col">Metric</th><th scope="col">T4</th><th scope="col">5090</th>'
  const body = table.createTBody()
  for (const [title, fn] of columns) {
    const line = body.insertRow()
    line.innerHTML = '<th scope="row"></th><td></td><td></td>'
    line.cells[0].textContent = title
    sources.forEach((g,i) => {line.cells[i+1].textContent = fn(g)})
  }
  return table
}
function scores() {
  const set = rows.filter(r => r.model === model.value && !r.style && r.id !== 'past-hint')
  const a = medianSpeed(set.map(r => r.t4)), b = medianSpeed(set)
  el('ratio').textContent = fmt(a/b)+'×'
  el('summary').textContent = 'Median RTF fell from '+fmt(a)+' to '+fmt(b)+' across 13 neutral lines on this checkpoint.'
  el('tables').replaceChildren(metrics(set,'en'),metrics(set,'hi'))
  el('takeaway').textContent = model.value === 'original'
    ? 'The two takes sound very close. The same 1.08-second gap remains before “चलो”. Whisper heard “canoes” on the T4 and “canoe” on the 5090. The Hindi score moved the other way on the tea invitation.'
    : 'The newer weights also ran faster on the 5090. The Hindi recognizer made fewer errors, while the English recognizer made more. Listen to the birch canoe sentence and the Hindi question.'
}
function stopPair(message = '') {
  generation++
  playingPair = false
  pair.textContent = 'Play A then B'
  el('status').textContent = message
}
function card(r,i) {
  const wrap = el(i ? 'rtx' : 't4')
  wrap.innerHTML = '<h3><b></b></h3><audio controls preload="metadata"></audio><dl></dl>'
  const h = wrap.querySelector('h3')
  h.firstChild.textContent = i ? 'B' : 'A'
  h.append(devices[i])
  const a = wrap.querySelector('audio')
  a.setAttribute('aria-label',devices[i]+' · '+prompts[sample.value])
  a.src = (i ? '' : '../audio/')+r.file
  const dl = wrap.querySelector('dl')
  for (const [label,value] of [['Render',fmt(r.runtime)+' s'],['Audio',fmt(r.seconds)+' s'],['RTF',fmt(rtf(r))]]) {
    const col = document.createElement('div')
    col.innerHTML = '<dt></dt><dd></dd>'
    col.firstChild.textContent = label
    col.lastChild.textContent = value
    dl.append(col)
  }
  a.onplay = () => {
    players[1-i].pause()
    el('status').textContent = 'Playing '+devices[i]
  }
  a.onpause = () => {
    if (!a.ended && players.every(p => p.paused)) stopPair('Paused')
  }
  a.onended = () => {
    if (i || !playingPair) return stopPair('Finished')
    const run = generation
    el('status').textContent = 'Next up · '+devices[1]
    setTimeout(() => {if (generation === run && playingPair) start(1)}, 350)
  }
  a.onerror = () => stopPair('Unable to load this clip. Try again or select another sample.')
  return a
}
function start(i) {
  const run = generation
  players[i].currentTime = 0
  players[i].play().catch(() => {
    if (generation === run) stopPair('Press play on '+devices[i]+' to continue.')
  })
}
function render() {
  for (const p of players) {
    p.onplay = p.onpause = p.onended = p.onerror = null
    p.pause()
  }
  stopPair(sample.value === 'raw' ? 'First render includes startup work inside generation.' : 'Unedited · 48 kHz · AI-generated speech')
  const r = rows.find(r => r.id === sample.value && r.model === model.value)
  el('sentence').lang = r.language
  el('sentence').textContent = r.text
  el('style').textContent = r.style || 'No delivery instruction'
  players = [card(r.t4,0),card(r,1)]
  el('permalink').href = '#'+r.model+'/'+r.id
  scores()
  pair.disabled = false
}
function fromLink() {
  const [version, id] = location.hash.slice(1).split('/')
  model.value = version === 'recent' ? 'recent' : 'original'
  sample.value = Object.hasOwn(prompts,id) ? id : 'joy'
  render()
}
async function init() {
  const res = await fetch('results.json')
  if (!res.ok) throw new Error('Report unavailable')
  rows = (await res.json()).rows
  for (const [id, title] of Object.entries(prompts)) {
    const lang = rows.find(r => r.id === id).language
    sample.add(new Option((lang==='en'?'English':'Hindi')+' · '+title,id))
  }
  fromLink()
  window.addEventListener('hashchange',fromLink)
  model.onchange = sample.onchange = () => {
    render()
    history.replaceState(null,'',el('permalink').href)
  }
  pair.onclick = () => {
    const running = playingPair
    stopPair()
    for (const p of players) p.pause()
    if (running) return
    playingPair = true
    pair.textContent = 'Stop comparison'
    start(0)
  }
}
init().catch(() => {
  el('sentence').textContent = 'Couldn’t load the comparison.'
  el('status').textContent = 'Reload the page or open the raw results below.'
})
