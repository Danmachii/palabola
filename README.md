# Palabola (Head Soccer 2D)

Game sepak bola kepala (*head soccer*) 2D berbasis Python dan `pygame-ce` untuk pertandingan 1 lawan 1 secara lokal, baik melawan Bot AI maupun 2 pemain manual pada satu keyboard.

## Fitur Utama

- **Fisika pantulan & tumbukan**: Simulasi gravitasi pemain dan bola, gesekan udara dan tanah, pantulan dinding lapangan, tiang sudut, atap mistar gawang, serta impuls sundulan dan tendangan.
- **Bot AI prediktif**: `BotAI` mensimulasikan lintasan jatuh bola hingga 90 frame ke depan untuk menentukan posisi bertahan, lompatan sapuan, dan momen menendang.
- **Mode 1P vs Bot AI & 2P lokal**: Tekan `TAB` kapan saja (di menu maupun saat bermain) untuk mengganti kontrol Player 2 antara Bot AI dan keyboard manual.
- **Alur pertandingan lengkap**: Mencakup layar menu awal (`menu`), pertandingan 60 detik (`playing`), jeda perayaan gol (`goal`), layar jeda (`paused`), dan layar hasil akhir (`game_over`).
- **Audio prosedural**: Efek suara untuk tendangan, sundulan, pantulan bola/tiang, gol, peluit mulai, dan peluit akhir pertandingan disintesis langsung lewat `pygame.mixer` tanpa file audio eksternal, dilengkapi tombol mute (`M`) serta indikator speaker pada HUD.

## Prasyarat

- Python 3.10 atau lebih baru
- Dependensi pada `requirements.txt` (`pygame-ce>=2.5.0`)

## Instalasi & Menjalankan

1. Masuk ke direktori proyek:
   ```powershell
   cd "d:\ALL CODE\Personal\headsoccer"
   ```
2. (Opsional) Buat dan aktifkan virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Pasang dependensi:
   ```powershell
   pip install -r requirements.txt
   ```
4. Jalankan game:
   ```powershell
   python main.py
   ```

Jendela game akan terbuka pada resolusi 1000x600 dengan target 60 FPS.

## Kontrol

| Fungsi / Pemain | Tombol |
| :--- | :--- |
| **Mulai pertandingan (Menu)** | `Enter` / `Space` |
| **Player 1 (Biru)** | `A` (Kiri), `D` (Kanan), `W` (Lompat), `S` (Tendang) |
| **Player 2 (Merah - Manual)** | `Panah Kiri`, `Panah Kanan`, `Panah Atas` (Lompat), `Panah Bawah` (Tendang) |
| **Toggle Mode AI / Manual** | `TAB` |
| **Pause / Lanjutkan** | `P` / `Esc` |
| **Mute / Unmute Audio** | `M` |
| **Mulai Ulang (Pause / Game Over)** | `R` |
| **Kembali ke Menu (Game Over)** | `Esc` |

## Struktur Proyek

```text
headsoccer/
├── main.py                  # Entry point untuk menjalankan Game
├── game.py                  # Class Game (loop utama, state, input, timer, skor)
├── config.py                # Konstanta layar, fisika, ukuran gawang, palet warna
├── physics.py               # Resolusi tumbukan antar pemain dan pemain dengan bola
├── renderer.py              # Class Renderer (stadion, entitas, HUD, overlay)
├── sound.py                 # Class SoundManager (sintesis audio prosedural & mute)
├── requirements.txt         # Daftar dependensi (pygame-ce>=2.5.0)
├── .gitignore               # Pengecualian cache Python, venv, dan file lokal
└── entities/
    ├── __init__.py          # Ekspor package entities
    ├── pemain.py            # Class Player (state, gerak, lompat, hitbox tendang)
    ├── bola.py              # Class Ball (gravitasi, pantulan batas lapangan)
    ├── gawang.py            # Class Goal (pantulan tiang/mistar & deteksi gol)
    └── bot_ai.py            # Class BotAI (prediksi lintasan bola & kontrol AI)
```

## Pemecahan Masalah

- **`ModuleNotFoundError: No module named 'pygame'`**: Instal dependensi pada environment aktif dengan `pip install -r requirements.txt`.
- **Tidak ada suara**: Periksa indikator `[M]` di pojok kanan atas HUD untuk memastikan audio tidak dalam status mute, serta pastikan perangkat output audio aktif. Pada lingkungan tanpa perangkat audio, game tetap berjalan tanpa suara.
