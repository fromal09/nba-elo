// Players the data renamed (one career that had been split under two names: see NAME_ALIASES in
// scripts/build_elo.py). Cards, wishes and lineups that carry an old name move to the new one, once.
export const RENAMES = {
  'Norm Van': 'Norm Van Lier', 'Dick Van': 'Dick Van Arsdale', 'Tom Van': 'Tom Van Arsdale', 'Jojo White': 'Jo Jo White',
  'Jan Van Breda Kolff': 'Jan van Breda Kolff', 'Larue Martin': 'LaRue Martin', 'Garfield Heard': 'Gar Heard',
  'Charlie Johnson': 'Charles Johnson', 'Emanuel Leaks': 'Manny Leaks', 'Fred Boyd': 'Freddie Boyd',
  'Isaac Stallworth': 'Bud Stallworth', 'John Clemens': 'Barry Clemens', 'Johnny Warren': 'John Warren',
  'Lou Dampier': 'Louie Dampier', 'Luke Rackley': 'Luther Rackley', 'Luther Burden': 'Ticky Burden',
  'Roland Taylor': 'Fatty Taylor', 'Tommy Patterson': 'Tom Patterson', 'William Averitt': 'Bird Averitt',
  'Ted, Hound': 'Ted McClain', 'Double D': 'Dwight Davis', 'Eldo Garrett': 'Dick Garrett', 'Dennis Layton': 'Mo Layton',
  'Arthur Williams': 'Art Williams',
  'A.J. Green': 'AJ Green', 'GG Jackson II': 'GG Jackson', 'Robert Williams': 'Robert Williams III', 'Ron Holland': 'Ronald Holland II',
  'Xavier Tillman Sr.': 'Xavier Tillman', 'Egor D\u0451min': 'Egor D\u00ebmin', 'Trey Jemison': 'Trey Jemison III', 'Trevon Scott': 'Tre Scott',
  'Edward Davis': 'Mickey Davis', 'Eugene Kennedy': 'Goo Kennedy', 'Russell Lee': 'Russ Lee',
}

// Two people the data had under one name (scripts/player_identity.py): the cards from the other man's games move to his name.
// [name on the card, first season, last season, teams or null for all, his name]. Change the two files together
export const SPLITS = [
  ['Jaren Jackson Jr.', 1989, 2001, null, 'Jaren Jackson'],
  ['Glen Rice', 2013, 2014, null, 'Glen Rice Jr.'],
  ['Roger Brown', 1972, 1979, ['LAL', 'CAR', 'SAS', 'VIR', 'DEN', 'DET', 'CHI'], 'Roger Brown (1972)'],
  ['Bill Bradley', 1967, 1967, ['KEN'], 'Bill Bradley (1967)'],
  ['Bill Smith', 1961, 1961, null, 'Bill Smith (1961)'],
  ['Bob Duffy', 1946, 1946, null, 'Bob Duffy (1946)'],
  ['Bobby Wilson', 1967, 1967, null, 'Bobby Wilson (1967)'],
  ['Cedric Henderson', 1986, 1986, null, 'Cedric Henderson (1986)'],
  ['Charlie Davis', 1981, 1989, null, 'Charles Davis'],
  ['David Vaughn', 1995, 1998, null, 'David Vaughn (1995)'],
  ['Don Smith', 1948, 1948, null, 'Don Smith (1948)'],
  ['Freddie Lewis', 1948, 1949, null, 'Freddie Lewis (1948)'],
  ['George King', 2018, 2021, null, 'George King (2018)'],
  ['Jack Turner', 1961, 1961, null, 'Jack Turner (1961)'],
  ['Ken Johnson', 2002, 2002, null, 'Ken Johnson (2002)'],
  ['Luke Jackson', 2004, 2007, null, 'Luke Jackson (2004)'],
  ['Mark Jones', 1983, 1983, null, 'Mark Jones (1983)'],
  ['Matt Guokas', 1946, 1946, null, 'Matt Guokas (1946)'],
  ['Michael Smith', 1989, 1994, ['BOS', 'LAC'], 'Michael Smith (1989)'],
  ['Steven Smith', 2006, 2006, null, 'Steven Smith (2006)'],
  ['Tony Jackson', 1980, 1980, null, 'Tony Jackson (1980)'],
  ['Tony Mitchell', 2013, 2013, ['MIL'], 'Tony Mitchell (MIL)'],
  ['Willie Jones', 1982, 1983, null, 'Hutch Jones'],
  ['Charles Smith (1988)', 1997, 2005, null, 'Charles Smith (1997)'],
  ['Charles Jones (1998)', 1997, 1997, ['HOU'], 'Charles Jones (1983)'],
  ['Chris Johnson (2012)', 2012, 2012, ['MIN'], 'Chris Johnson (2010)'],
  ['Eddie Johnson (1981)', 1986, 1986, ['OKC'], 'Eddie Johnson (1977)'],
  ['George Johnson (1978)', 1970, 1970, null, 'George Johnson (1970)'],
  ['George Johnson (1978)', 1976, 1976, null, 'George Johnson (1972)'],
  ['Nate Williams', 1971, 1978, null, 'Nate Williams (1971)'],
  ['Walker Russell', 1982, 1987, null, 'Walker Russell (1982)'],
]
// Washington's two Charles Joneses in 1988-89: the younger one's games, with [minutes, points] where both played
const CJ84 = { '1988-12-06': [19, 0], '1988-12-07': [17, 1], '1988-12-09': [15, 8], '1988-12-13': [9, 2], '1988-12-17': [11, 2],
  '1988-12-18': [4, 0], '1989-02-17': [7, 0], '1989-02-18': [4, 2], '1989-02-21': [5, 0], '1989-02-25': [4, 0], '1989-03-07': [7, 2],
  '1989-03-10': [2, 1], '1989-03-22': [16, 5], '1989-03-23': [7, 2], '1989-03-25': [11, 4], '1989-03-28': [7, 0], '1989-03-29': [12, 2],
  '1989-04-02': [4, 2], '1989-04-10': [10, 2], '1989-04-20': [6, 0], '1989-04-23': [10, 3] }
for (const d of ['1988-12-21', '1988-12-25', '1988-12-26', '1988-12-30', '1989-01-04', '1989-01-06', '1989-01-07', '1989-01-10', '1989-01-12',
  '1989-01-13', '1989-01-16', '1989-01-19', '1989-01-21', '1989-01-26', '1989-01-27', '1989-01-29', '1989-01-31', '1989-02-01', '1989-02-03',
  '1989-02-04', '1989-02-07', '1989-02-09']) CJ84[d] = null

// Whose card it is now, or null when the name on it is right. Game and Peak cards carry the name in row.n, Season cards in n
export function splitName(card) {
  const name = card?.kind === 'season' ? card.n : card?.row?.n
  if (!name) return null
  const s = Number(String(card.s || '').slice(0, 4)), team = String(card.t || '').split('@')[0]
  if (name === 'Charles Jones (1983)' && s === 1988 && card.date in CJ84) {
    const w = CJ84[card.date]
    if (!w || (Math.round(card.row.mp) === w[0] && card.row.pts === w[1])) return 'Charles Jones (1984)'
  }
  const r = SPLITS.find(([old, a, b, teams]) => old === name && s >= a && s <= b && (!teams || teams.includes(team)))
  return r ? r[4] : null
}

// Put a card in its player's right name: row.n on Game and Peak cards, n on Season cards, and the ref (a ruby card's goes on after
// the name). If the ref is taken, meaning the user already keeps this card under the right name, only the printed name changes
async function moveCard(t, table, { id, user_id, ref, card }, name) {
  const season = card.kind === 'season', old = season ? card.n : card.row.n
  const at = `${ref}|`.lastIndexOf(`|${old}|`)
  const next = season ? { ...card, n: name } : { ...card, row: { ...card.row, n: name } }
  let to = at < 0 ? ref : `${ref.slice(0, at)}|${name}${ref.slice(at + 1 + old.length)}`
  if (table === 'cards' && to !== ref && (await t`select 1 from cards where user_id = ${user_id} and ref = ${to}`).length) to = ref
  await t`update ${t(table)} set card = ${t.json(next)}, ref = ${to} where id = ${id}`
}
const cardsNamed = (t, table, names) => t`select id, user_id, ref, card from ${t(table)}
  where card->'row'->>'n' = any(${names}) or (card->>'kind' = 'season' and card->>'n' = any(${names}))`

// Runs once. Special cards that name several players (Duels, Rivalries, Duos, Starting Fives) keep the names they were printed with
async function applySplits(t) {
  const id = 'splits:2026-12-29'
  if ((await t`select 1 from renames_done where old = ${id}`).length) return
  const olds = [...new Set(SPLITS.map(r => r[0])), 'Charles Jones (1983)']
  for (const table of ['cards', 'sold']) {
    for (const row of await cardsNamed(t, table, olds)) {
      const name = splitName(row.card)
      if (name) await moveCard(t, table, row, name)
    }
  }
  await t`insert into renames_done (old) values (${id}) on conflict do nothing`
}

export async function applyRenames(t) {
  await t`create table if not exists renames_done (old text primary key, done_at timestamptz not null default now())`
  const done = new Set((await t`select old from renames_done`).map(r => r.old))
  const todo = Object.keys(RENAMES).filter(old => !done.has(old))
  if (todo.length) {
    for (const table of ['cards', 'sold']) {
      for (const row of await cardsNamed(t, table, todo)) await moveCard(t, table, row, RENAMES[row.card.kind === 'season' ? row.card.n : row.card.row.n])
    }
  }
  for (const old of todo) {
    const name = RENAMES[old], tail = '|' + old
    // The same open wish under both names is one wish
    await t`delete from wishes w where name = ${old} and fulfilled_at is null and exists (select 1 from wishes x where x.user_id = w.user_id
      and x.name = ${name} and x.fulfilled_at is null and coalesce(x.season, '') = coalesce(w.season, '') and coalesce(x.tier, '') = coalesce(w.tier, ''))`
    await t`update wishes set name = ${name} where name = ${old}`
    await t`update lineups set player = ${name} where player = ${old}`
    await t`update potd_picks set player = ${name} where player = ${old}`
    // Finished-season payouts are once per player and season
    await t`update coin_ledger l set ref = left(ref, length(ref) - ${tail.length}) || ${'|' + name}
      where ref like 'season|%' and right(ref, ${tail.length}) = ${tail} and not exists (select 1 from coin_ledger x where x.user_id = l.user_id
        and x.kind = l.kind and x.ref = left(l.ref, length(l.ref) - ${tail.length}) || ${'|' + name})`
    await t`insert into renames_done (old) values (${old}) on conflict do nothing`
  }
  await applySplits(t)
}
