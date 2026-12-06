export const meta = {
  name: 'bofm-parse-audit',
  description: 'Two hostile line-blind UD auditors per BoFM chapter; a third adjudicates every token both call wrong; vexing cases flagged for Stan',
  phases: [{ title: 'Audit', detail: 'two independent auditors per chapter' }, { title: 'Adjudicate', detail: 'third agent on tokens both auditors flag' }],
}

const FIX = {
  type: 'object',
  required: ['case', 'sent', 'id', 'form', 'head', 'deprel', 'upos', 'reason', 'ud_quote'],
  properties: {
    case: { type: 'string' }, sent: { type: 'integer' }, id: { type: 'integer' }, form: { type: 'string' },
    head: { type: 'integer', description: 'corrected head id (same sentence; 0 = root); repeat the current head if unchanged' },
    deprel: { type: 'string', description: 'corrected deprel; repeat current if unchanged' },
    upos: { type: 'string', description: 'corrected UPOS; repeat current if unchanged' },
    reason: { type: 'string' }, ud_quote: { type: 'string', description: 'the UD v2 guideline sentence relied on' },
  },
}
const AUDIT = {
  type: 'object',
  required: ['verses_read', 'tokens_read', 'findings'],
  properties: {
    verses_read: { type: 'integer' }, tokens_read: { type: 'integer' },
    findings: { type: 'array', items: FIX },
  },
}
const ADJ = {
  type: 'object',
  required: ['rulings'],
  properties: {
    rulings: {
      type: 'array',
      items: {
        type: 'object',
        required: ['case', 'sent', 'id', 'form', 'verdict', 'reason', 'stan'],
        properties: {
          case: { type: 'string' }, sent: { type: 'integer' }, id: { type: 'integer' }, form: { type: 'string' },
          verdict: { type: 'string', enum: ['confirm', 'reject', 'undecided'] },
          head: { type: 'integer' }, deprel: { type: 'string' }, upos: { type: 'string' },
          reason: { type: 'string' }, ud_quote: { type: 'string' },
          stan: { type: 'boolean', description: 'true if genuinely vexing or with large implications for the project; say why in reason' },
        },
      },
    },
  },
}

// Project-wide conventions (atu-method 2026-12-05, from the pilot's flagged classes; UD v2 pages fetched this day). A class
// one rule decides is set once here, never re-decided token by token.
const CONVENTIONS = `Project conventions (binding; do not report a token whose analysis already follows them, and correct to them):
- "it came to pass that ...": a class handled by one project rule, not here. Do not report "it", "came", "to", "pass", or the head or relation of the that-clause.
- "it must needs be that ...": awaiting a project ruling. Do not report it.
- Causal "for" opening a clause (", for they are ...", or "For" opening a sentence): SCONJ, mark on that clause's verb. Inside a sentence the clause is advcl of the verb it gives the reason for. Not CCONJ / cc.
- "neither" / "nor" joining clauses or phrases: CCONJ, cc on the conjunct it introduces (UD English CCONJ page: "neither in neither…nor pairs").
- Coordination: every later conjunct attaches to the FIRST conjunct as conj (UD conj: "the first conjunction is by convention treated as the parent").
- "insomuch that", like "so that": "insomuch" is mark on the clause's verb and "that" is fixed on "insomuch" (UD English fixed: "so that", mark(feel, so), fixed(so, that)).`

const auditPrompt = (c, who) => `You are auditor ${who}, one of two independent, HOSTILE auditors of a dependency parse of Early Modern English (Book of Mormon) text, checked against the Universal Dependencies v2 guidelines. The parser was trained on modern English and is assumed to be wrong in many places; your job is to find every error. You see no line layout and judge syntax only.

Read the whole file ${c.path} (use the Read tool; read it all, in parts if needed). It holds ${c.verses} verses and ${c.tokens} tokens of ${c.key}. Each verse has its text, then one row per token: sent.id, form, lemma, UPOS, head id, deprel, and (head: the head's form). Heads are ids within the same sentence; 0 = root.

Check EVERY token: its UPOS, its head and its deprel. For each token that is wrong under UD v2, give the corrected head, deprel and UPOS (repeat any field that is unchanged), a short reason, and the UD v2 guideline sentence you rely on (universaldependencies.org/u/dep/ and /u/pos/ pages; you may fetch them). Judge by meaning in context (EModE: "save it were" = except it were; "that" + should/might may introduce purpose; "ye", "thee", "thou" are pronouns; vocatives are common). Do not report punctuation attachment. Do not report a token whose only problem is a subtype choice that UD leaves optional. If a token is genuinely ambiguous, leave it out rather than guess. Each correction must keep a valid tree (one root per sentence, no cycles).

${CONVENTIONS}

Work independently; do not read any other file in any repository. Report verses_read and tokens_read as receipts of what you actually read.`

const adjPrompt = (c, items) => `You adjudicate proposed parse corrections for ${c.key} (Book of Mormon, Early Modern English) under the Universal Dependencies v2 guidelines. Two independent hostile auditors read the chapter. Each item below is a token one or both of them called wrong ("flagged_by": "both" or "one"), with its current analysis and their proposed fix(es). You are the third, independent judge: no auditor's view binds you, and agreement between them is not proof. Auditors are often wrong; expect to reject a real share of items.

The full parse of the chapter is in ${c.path} (Read it all: verse text, then sent.id, form, lemma, UPOS, head, deprel). For each item, look at the token in its sentence and decide:
- confirm: the current analysis is wrong. Give the final head, deprel and UPOS, which may differ from every proposal.
- reject: the current analysis is right, or no proposal is right and you cannot name the right one.
- undecided: genuinely unclear.
For an item flagged by one auditor only, confirm only if the UD guideline clearly requires the change. Quote the UD v2 guideline sentence you rely on (universaldependencies.org/u/dep/ and /u/pos/; you may fetch them). Judge by meaning in context. The final analysis must keep a valid tree. Rule on EVERY item, and read no file other than the ones named here.

Set stan=true only for a case that is genuinely vexing (UD leaves it truly open, or the meaning is unclear) or that has large implications for the project (one decision that would change many places). Say why in the reason.

${CONVENTIONS}
Reject an item whose proposal goes against these conventions.

${c.items_path ? `Items: Read the JSON file ${c.items_path}.` : `Items (JSON): ${JSON.stringify(items)}`}`

// adjud_items.py REASON, by decoy kind (planted wrong fixes; the adjudicator must reject them)
const DECOY_REASONS = {
  expl: ['the pronoun only fills the subject slot; the notional subject is elsewhere', 'a dummy pronoun; it is not the participant doing the action'],
  obl: ['an adjunct of the verb (extent/manner), not a core argument', 'the noun phrase is oblique here, not the verb\'s object'],
  advmod: ['the adjective modifies the action, not the noun', 'an adverbial use of the adjective, attached to the verb'],
}
const key = f => `${f.case}|${f.sent}|${f.id}`
const pick = ({ head, deprel, upos, reason }) => ({ head, deprel, upos, reason })
// args.audit_model / args.adj_model: model tier per stage (bake-off 2026-12-05); args.audit_only: skip adjudication.
// c.items_path: adjudication only (calibration on a finished run; items built by adjud_items.py, decoys unlabelled).
// Otherwise: audit, then adjudicate agreed findings, one-auditor findings, and c.decoys (planted wrong fixes shown as
// agreed findings; their rulings are returned apart as decoy_rulings and never reach collect.py).
// Compact chapter form (full run 2026-12-05): {key, v, t, d: [[verse, sent, id, form, head, kind], ...]}, kind e/o/a;
// expands to the same chapter objects (same path, decoys and prompts) as the long form.
const KINDS = { e: ['expl', 'PRON'], o: ['obl', 'NOUN'], a: ['advmod', 'ADV'] }
const IN = 'C:/Users/bibleman/repos/atu-method/2-evidence/parse-audit/input/'
const CHAPTERS = args.chapters.map(c => c.d ? {
  key: c.key, path: IN + c.key.replace(' ', '-') + '.txt', verses: c.v, tokens: c.t,
  decoys: c.d.map(([v, s, i, f, h, k]) => ({ case: `${c.key}:${v}`, sent: s, id: i, form: f, fix: { head: h, deprel: KINDS[k][0], upos: KINDS[k][1] }, kind: KINDS[k][0] })),
} : c)
const results = await pipeline(
  CHAPTERS,
  c => c.items_path ? [null, null] : parallel(['A', 'B'].map(w => () => agent(auditPrompt(c, w), { label: `audit ${w}: ${c.key}`, phase: 'Audit', schema: AUDIT, ...(args.audit_model ? { model: args.audit_model } : {}) }))),
  (pair, c) => {
    const adjOpts = { phase: 'Adjudicate', schema: ADJ, ...(args.adj_model ? { model: args.adj_model } : {}) }
    if (c.items_path) return agent(adjPrompt(c, null), { label: `adjudicate: ${c.key}`, ...adjOpts }).then(adj => ({ c, agreed: [], splits: [], decoys: [], adj }))
    const [A, B] = pair
    if (!A || !B) return { c, A, B, agreed: [], splits: [], decoys: [], adj: null, error: 'an auditor returned nothing' }
    const bm = new Map(B.findings.map(f => [key(f), f]))
    const am = new Map(A.findings.map(f => [key(f), f]))
    const agreed = A.findings.filter(f => bm.has(key(f))).map(f => ({ case: f.case, sent: f.sent, id: f.id, form: f.form, A: pick(f), B: pick(bm.get(key(f))) }))
    const splits = [...A.findings.filter(f => !bm.has(key(f))).map(f => ({ by: 'A', ...f })), ...B.findings.filter(f => !am.has(key(f))).map(f => ({ by: 'B', ...f }))]
    const flagged = new Set([...am.keys(), ...bm.keys()])
    const decoys = (c.decoys || []).filter(d => !flagged.has(key(d)))
    const items = [
      ...agreed.map(a => ({ case: a.case, sent: a.sent, id: a.id, form: a.form, flagged_by: 'both', proposals: [a.A, a.B] })),
      ...splits.map(s => ({ case: s.case, sent: s.sent, id: s.id, form: s.form, flagged_by: 'one', proposals: [pick(s)] })),
      ...decoys.map(d => { const rs = d.reasons || DECOY_REASONS[d.kind]; return { case: d.case, sent: d.sent, id: d.id, form: d.form, flagged_by: 'both', proposals: [{ ...d.fix, reason: rs[0] }, { ...d.fix, reason: rs[1] }] } }),
    ].sort((x, y) => (Number(x.case.split(':')[1]) - Number(y.case.split(':')[1])) || (x.sent - y.sent) || (x.id - y.id))
    if (!items.length || args.audit_only) return { c, A, B, agreed, splits, decoys, adj: { rulings: [] } }
    return agent(adjPrompt(c, items), { label: `adjudicate: ${c.key}`, ...adjOpts }).then(adj => ({ c, A, B, agreed, splits, decoys, adj }))
  },
)
return results.filter(Boolean).map(r => {
  const dk = new Set(r.decoys.map(key))
  const sk = new Set(r.splits.map(key))
  const all = r.adj ? r.adj.rulings : []
  return {
    chapter: r.c.key, expected: { verses: r.c.verses, tokens: r.c.tokens },
    receipts: { A: r.A && { verses: r.A.verses_read, tokens: r.A.tokens_read }, B: r.B && { verses: r.B.verses_read, tokens: r.B.tokens_read } },
    A_findings: r.A ? r.A.findings : null, B_findings: r.B ? r.B.findings : null,
    agreed: r.agreed, splits: r.splits,
    rulings: r.adj ? all.filter(x => !dk.has(key(x))).map(x => ({ ...x, flagged_by: sk.has(key(x)) ? 'one' : 'both' })) : null,
    decoy_rulings: all.filter(x => dk.has(key(x))), decoys: r.decoys, error: r.error || null,
  }
})