"""Звукова підсистема для візуалізації сортування."""

import threading
import math
import struct
import wave
import tempfile
import os

_sound_available = False
_use_winsound = False

try:
    import winsound
    _use_winsound = True
    _sound_available = True
except ImportError:
    pass

if not _sound_available:
    try:
        import subprocess
        _sound_available = True
    except ImportError:
        pass


class SoundEngine:
    """Генерує тони при порівнянні/обміні елементів."""

    def __init__(self):
        self.enabled = False
        self._min_freq = 200
        self._max_freq = 1000

    def toggle(self):
        self.enabled = not self.enabled
        return self.enabled

    def play_tone(self, value, max_value):
        """Відтворює тон відповідно до значення елементу."""
        if not self.enabled or not _sound_available:
            return

        freq = self._min_freq + (value / max(max_value, 1)) * (self._max_freq - self._min_freq)
        freq = int(freq)
        duration = 50  # мс

        # Запускаємо в окремому потоці щоб не блокувати GUI
        t = threading.Thread(target=self._beep, args=(freq, duration), daemon=True)
        t.start()

    def _beep(self, freq, duration_ms):
        """Platform-specific beep."""
        try:
            if _use_winsound:
                winsound.Beep(freq, duration_ms)
            else:
                self._beep_wave(freq, duration_ms)
        except Exception:
            pass

    def _beep_wave(self, freq, duration_ms):
        """Fallback: генеруємо WAV і відтворюємо через aplay/afplay."""
        try:
            sample_rate = 22050
            n_samples = int(sample_rate * duration_ms / 1000)
            samples = []
            for i in range(n_samples):
                t = i / sample_rate
                val = int(16000 * math.sin(2 * math.pi * freq * t))
                # Fade in/out
                env = min(i / 200, (n_samples - i) / 200, 1.0)
                val = int(val * env)
                samples.append(struct.pack('<h', val))

            tmp = tempfile.NamedTemporaryFile(suffix='.wav', delete=False)
            with wave.open(tmp.name, 'w') as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(sample_rate)
                wf.writeframes(b''.join(samples))
            tmp.close()

            # Try platform-specific player
            import subprocess
            import sys
            if sys.platform == 'darwin':
                subprocess.Popen(['afplay', tmp.name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            else:
                subprocess.Popen(['aplay', '-q', tmp.name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

            # Cleanup after a delay
            threading.Timer(0.5, lambda: os.unlink(tmp.name)).start()
        except Exception:
            pass

    def play_for_state(self, state):
        """Відтворює звук на основі стану алгоритму."""
        if not self.enabled:
            return
        indices = state.comparing or state.swapping or []
        if indices and state.array:
            max_val = max(state.array) if state.array else 1
            self.play_tone(state.array[indices[0]], max_val)
