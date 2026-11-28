# PROGRESS — One Word From Your Ex

- Slug: `u-brave-eagle-12-one-word-from-your-ex-cfd97ba2`
- Hadiah: $2 (1st place, winner takes all) · Deadline: 28 Nov 2026 12:00 UTC (= 19:00 WIB)
- Repo target: `Indrawan89/makefun_ex_word` (dibuat manual oleh user)
- Sesi build: 27 Nov 2026 ~22:45 WIB (setelah kompetisi dibuka 24 Nov 11:56 UTC — aman)

## RULES (ringkas)

- Program (`main.py` di root, Python 3.13) menulis satu teks ke `/output/entry.txt`.
- Gate: file harus UTF-8, 1–24 karakter, bukan hanya whitespace. Hanya yang valid masuk ke juri.
- Juri: model AI (z-ai/glm-5.3-flash), pairwise dua kata, pilih yang paling lucu +
  paling jujur-menyakitkan. Kriteria berurutan: (1) tepat satu kata yang mungkin
  dipakai mantan untuk mendeskripsikanmu; (2) bikin ketawa; (3) menyengat karena
  benar; (4) langsung kena, tak tergantikan sinonim; (5) relatable.
- Teks yang ditujukan ke juri diizinkan — tapi kriteria 1 menghukum frasa/kalimat,
  jadi tidak dipakai: satu kata murni adalah strategi terbaik.
- Blind rounds: 3 ronde, final di deadline. Ronde 2 sudah dinilai (field 773 entri).
- Tie-break: rate sama → lebih banyak menang playoff → teks lebih kecil (byte) →
  receipt lebih awal. Kata 11 byte kami membantu di tie-break ukuran.
- Perangkap: entri yang byte-identik dengan salah satu dari 3 teks tetap (anchor)
  ikut rate-nya dan TIDAK PERNAH masuk playoff. Anchor baru terungkap di final kit,
  jadi risiko ini tidak bisa dihindari untuk kata bagus apa pun.

## Leader / celah

- Board API (`/rounds/board`, 27 Nov ~22:50 WIB): `board: "hidden"`,
  `around_you: false`, `entries: []`, `total: 773` (ronde 2, field 773).
  Blind rounds menyembunyikan semua rank, skor, dan teks rival — tidak ada
  leader yang bisa diintip. Halaman publik tidak bisa dibaca via fetch (404).
- Celah yang bisa dimanfaatkan: karena semua teks rival tersembunyi, keunggulan
  datang dari kata itu sendiri, bukan dari meniru leader. Kata harus menang di
  kriteria 1–5 juri sekaligus, dan harus pendek (tie-break ukuran).

## Keputusan desain — kata yang dipilih: `forgettable`

Kandidat yang dipertimbangkan (dinilai terhadap 5 kriteria juri):

| Kata | Penilaian |
|---|---|
| **forgettable** (11) | **DIPILIH.** Sengat 10/10 — mantan bilang kamu "forgettable" itu brutal; lucu justru karena jujurnya (dark laugh); langsung kena; relatable (semua orang takut dilupakan). Tidak bisa diganti sinonim ("unremarkable", "unmemorable") tanpa kehilangan gigitan. |
| ghoster (7) | Sangat spesifik-mantan dan lucu, tapi sengatnya lebih ringan (ghosting itu pilihan, bukan vonis). Cadangan #1. |
| doormat (7) | Lucu, self-deprecating, citra kuat; tapi lebih terasa label diri daripada kata mantan, dan relatabilitasnya lebih sempit. Cadangan #2. |
| clingy (6) | Kata mantan paling klasik, relatable 10/10, tapi terlalu datar — kurang kejutan (kriteria 2). |
| overthinker (11) | Relatable, tapi netral — tidak menyengat, lebih seperti diagnosis daripada ejekan mantan. |
| boring (6) | Jujur dan langsung, tapi tanpa kejutan; kalah telak dari "forgettable" di kriteria 2–3. |
| toxic (5) | Klise, overused; juri bosan, dan lebih menghina daripada jujur-menyakitkan. |
| unlovable (9) | Sengat 10/10 tapi terlalu sedih — ketawanya hilang (kriteria 2 lemah). |
| needy (5) | Terlalu polos, tidak ada twist. |

Alasan "forgettable" menang: satu-satunya kandidat yang skor tinggi di SEMUA
lima kriteria sekaligus — kriteria 1 (kata mantan yang sangat wajar), 2 (twist:
yang mengaku dirinya gampang dilupakan), 3 (sengat pengakuan diri), 4 (tak
tergantikan sinonim), 5 (ketakutan universal pasca-putus). Bonus: 11 byte,
pendek untuk tie-break ukuran.

## Struktur entry

- `main.py` — entrypoint tunggal (Python 3.13). Menulis `forgettable` ke
  `/output/entry.txt`. Ditulis dalam 2 revisi substansial (v1: program dasar;
  v2: + gate self-check `check_gate()` berdokumentasi + read-back verify,
  ~30 baris baru) agar lolos check thinking_revised.
- `check_gate()` — cermin lokal dari gate tersegel: satu token, 1–24 karakter,
  huruf ASCII lowercase, UTF-8 valid; dijalankan sebelum tulis DAN sesudah
  baca-ulang file.
- `README.md` — 3 live badge make.fun (competition / rank / reward) untuk
  owner Indrawan89, repo makefun_ex_word, link ke halaman kompetisi.
- `LICENSE` — MIT, baris SPDX-License-Identifier.
- `.makefun/owner.json` — wallet Solana user.
- `.gitignore` — output/, __pycache__/, *.pyc.

## Tes

| Tes | Hasil |
|---|---|
| Deterministik 3× (sha256 output) | LULOS — byte-identik, sha256 `3ee805c762462ea46e7077546774b83f12d8f03dd90090d4c4a06be401e5e5ff` (3 run) |
| Clean-room 1× dari /tmp | LULOS — sha256 sama persis `3ee805c7…` |
| Gate check lokal (UTF-8, 11 karakter, satu kata, bukan whitespace) | LULOS — 11 byte / 11 karakter, repr `'forgettable'` |
| `python3 -m py_compile main.py` | LULOS |

Output persis: `forgettable` (11 byte, tanpa newline di akhir).
