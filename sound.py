from __future__ import annotations
from array import array
import math
import pygame


class SoundManager:
    def __init__(self) -> None:
        self.is_muted: bool = False
        self.is_available: bool = False
        self._sample_rate: int = 22050
        self._channels: int = 1
        self._sounds: dict[str, pygame.mixer.Sound] = {}

        try:
            if pygame.mixer.get_init() is None:
                pygame.mixer.init(frequency=22050, size=-16, channels=1, buffer=512)
            mixer_cfg = pygame.mixer.get_init()
            if mixer_cfg is None:
                return
            self._sample_rate, _, self._channels = mixer_cfg
            self.is_available = True
            self._build_sounds()
        except pygame.error:
            # Allow silent execution on headless environments without an audio device
            self.is_available = False

    def _build_sounds(self) -> None:
        self._sounds["kick"] = self._build_pitch_sweep(190.0, 85.0, 0.09, 0.38)
        self._sounds["header"] = self._build_pitch_sweep(250.0, 140.0, 0.075, 0.30)
        self._sounds["bounce"] = self._build_pitch_sweep(340.0, 210.0, 0.055, 0.22)
        self._sounds["goal"] = self._build_tone_sequence(
            [
                (523.25, 0.09, 0.30),
                (659.25, 0.09, 0.30),
                (783.99, 0.11, 0.32),
                (1046.50, 0.24, 0.35),
            ]
        )
        self._sounds["whistle"] = self._build_whistle(0.28, 0.26)
        self._sounds["game_over"] = self._build_tone_sequence(
            [
                (2600.0, 0.12, 0.22),
                (0.0, 0.05, 0.0),
                (2600.0, 0.12, 0.22),
                (0.0, 0.05, 0.0),
                (2600.0, 0.30, 0.24),
            ]
        )

    def _build_pitch_sweep(
        self,
        start_freq: float,
        end_freq: float,
        duration: float,
        volume: float,
    ) -> pygame.mixer.Sound:
        samples = array("h")
        total_frames = max(1, int(self._sample_rate * duration))
        max_amp = 32767
        phase = 0.0

        for frame in range(total_frames):
            progress = frame / total_frames
            freq = start_freq + (end_freq - start_freq) * progress
            phase += 2.0 * math.pi * freq / self._sample_rate
            attack = min(1.0, frame / max(1, int(self._sample_rate * 0.005)))
            envelope = attack * (1.0 - progress) ** 1.8
            value = int(max_amp * volume * envelope * math.sin(phase))
            for _ in range(self._channels):
                samples.append(value)

        return pygame.mixer.Sound(buffer=samples.tobytes())

    def _build_tone_sequence(
        self,
        notes: list[tuple[float, float, float]],
    ) -> pygame.mixer.Sound:
        samples = array("h")
        max_amp = 32767

        for frequency, duration, volume in notes:
            total_frames = max(1, int(self._sample_rate * duration))
            for frame in range(total_frames):
                if frequency <= 0.0 or volume <= 0.0:
                    value = 0
                else:
                    t = frame / self._sample_rate
                    progress = frame / total_frames
                    attack = min(1.0, frame / max(1, int(self._sample_rate * 0.008)))
                    envelope = attack * (1.0 - progress) ** 1.3
                    value = int(max_amp * volume * envelope * math.sin(2.0 * math.pi * frequency * t))
                for _ in range(self._channels):
                    samples.append(value)

        return pygame.mixer.Sound(buffer=samples.tobytes())

    def _build_whistle(self, duration: float, volume: float) -> pygame.mixer.Sound:
        samples = array("h")
        total_frames = max(1, int(self._sample_rate * duration))
        max_amp = 32767
        phase = 0.0

        for frame in range(total_frames):
            t = frame / self._sample_rate
            progress = frame / total_frames
            # Rapid frequency modulation mimics a referee pea whistle trill
            freq = 2750.0 + 135.0 * math.sin(2.0 * math.pi * 34.0 * t)
            phase += 2.0 * math.pi * freq / self._sample_rate
            attack = min(1.0, frame / max(1, int(self._sample_rate * 0.015)))
            release = min(1.0, (total_frames - frame) / max(1, int(self._sample_rate * 0.04)))
            envelope = attack * release
            value = int(max_amp * volume * envelope * math.sin(phase))
            for _ in range(self._channels):
                samples.append(value)

        return pygame.mixer.Sound(buffer=samples.tobytes())

    def toggle_mute(self) -> bool:
        self.is_muted = not self.is_muted
        return self.is_muted

    def _play(self, key: str) -> None:
        if self.is_muted or not self.is_available:
            return
        sound = self._sounds.get(key)
        if sound is not None:
            sound.play()

    def play_kick(self) -> None:
        self._play("kick")

    def play_header(self) -> None:
        self._play("header")

    def play_bounce(self) -> None:
        self._play("bounce")

    def play_goal(self) -> None:
        self._play("goal")

    def play_whistle(self) -> None:
        self._play("whistle")

    def play_game_over(self) -> None:
        self._play("game_over")
