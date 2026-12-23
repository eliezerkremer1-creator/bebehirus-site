# Pesukim in the Tur – nikud and mar'eh makom

Rule from the author: every pasuk quoted in the Tur part of the sefer must be written WITH NIKUD (no te'amim) and have its mar'eh makom (ספר פרק, פסוק) in the line's @@ refs.

Tools (already written, use them):
- `/home/claude/tanach/pes.py` – Tanach index (Otzaria text, kri used). `find`, `ref`, `voc`.
- `/home/claude/tanach/apply.py decisions.json` – applies decisions. Each item:
  `{"f": "<file path>", "li": <0-based line index>, "q": "<the quote exactly as it is between ״ ״ now>", "ref": "ישעיה נח, יג"}`
  It replaces the quote with the vocalized words of that pasuk (keeping a trailing וגו׳/וכו׳), writes ה׳ for the Name, and adds the ref to the line's @@ (or creates @@). Add `"only_ref": true` when the Tur quotes the pasuk loosely / not word for word, so only the ref is added.
  It prints NOMATCH when the quote's words are not found in that pasuk – then check (maybe another pasuk, or use only_ref).
- Candidate list for your files: `/tmp/oc_pes.json` (all ״…״ quotes in Tur lines, with Tanach hits: [ref, word index, exact?]). Filter it to your files.
- To look up a pasuk: `python3 -c "import sys;sys.path.insert(0,'/home/claude/tanach');from pes import *; print([ (ref(vi),' '.join(VERSES[vi][3])) for vi,i,e in find([key(w) for w in 'ושמרתם את השבת'.split()])][:5])"`

What to decide for every quote:
1. Is it really a pasuk quoted from Tanach? NOT pesukim: names of berachos/tefillos and nusach (״שומע תפלה״, ״יעלה ויבא״, ״והוא רחום״ as the tefillah, ״רפאנו״…), quotes from Mishna/Gemara/Rishonim, the Tur's own words. A pasuk said as part of tefillah (e.g. ״אשרי״ = תהלים קמה, ״הודו״ in Pesukei d'Zimra, the pesukim of Kriyas Shema when the Tur quotes their words) – IS a pasuk: vocalize and give the ref. A bare name of a tefillah/section that is just a title (״אשרי״, ״הודו״, ״ויבא עמלק״ as the name of a reading) – give the ref of its first pasuk and vocalize it, since it is the words of the pasuk.
2. Which pasuk exactly – use the context (שנאמר / דכתיב / the halacha / the Beis Yosef / the @@ refs already on the line). When several pesukim share the words, pick the one the Tur means; if truly unclear, choose the one the Gemara/BY brings and note it in the log.
3. One-word quotes (״לכם״, ״וכבדתו״, ״שמור״): if it is a word of a pasuk the Tur is darshening, vocalize and add the ref of that pasuk. If it is not clearly from a specific pasuk – leave it.
4. Also check Tur lines with שנאמר / דכתיב / כתיב / קרא / שנא׳ that quote a pasuk WITHOUT ״ ״ – if you find one, first put ״ ״ around the pasuk words yourself (edit the file; nothing else changes) and then apply.
5. Never change any other word of the Tur. Don't touch B lines, #G, #SA and below.

After applying, run cmpx on your simanim to see that only nikud/spelling-of-the-pasuk changed:
`cd /home/claude/tur && python3 scripts/cmpx.py tur data N N` is for OC numbering (data paths differ: data/oc, data/sh, tmp/book) – if cmpx doesn't fit the path, instead diff each file against `/tmp/bk2/<same relative path, e.g. /tmp/bk2/data/oc/420.txt>` (backup from before) and check that every changed line changed only inside ״…״ and the @@ part.

Log every decision that was not obvious to `/home/claude/tur/tmp/pes_log_<group>.md` (siman | quote | ref | why). At the end report: how many pesukim vocalized, refs added, quotes judged not-pasuk, doubtful ones.
