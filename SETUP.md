# SETUP.md - Hands-Free Aider on Kali Linux (2008 iMac / EMC 2210)

This setup is optimized for older hardware running 64-bit Kali Linux. It uses **cloud STT** (fast on weak CPUs), **espeak-ng** for TTS, **pipx**, and **pexpect** for automatic Aider control.

## 1. System Packages (Install Separately)

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y espeak-ng portaudio19-dev python3-pyaudio git python3 python3-pip
```

## 2. Install pipx (Your Preferred Method)

```bash
python3 -m pip install --user pipx
python3 -m pipx ensurepath
# Close and reopen terminal, or run:
source ~/.bashrc
```

## 3. Install Aider via pipx

```bash
pipx install aider-chat
```

## 4. Install Voice Dependencies via pipx / pip

```bash
pipx install openai pexpect
python3 -m pip install --user speechrecognition pyaudio
```

## 5. Set OpenAI API Key

```bash
export OPENAI_API_KEY=sk-your-key-here
```

## 6. Clone This Repo

```bash
git clone https://github.com/111-bli/aider-kali-handsfree.git
cd aider-kali-handsfree
```

## 7. Run the Hands-Free Script

```bash
python3 voice_aider.py
```

It will calibrate your microphone, then wait for the wake word **"Hey Aider"**.

After the wake word, speak naturally. The script will feed commands to Aider automatically and speak responses back using espeak-ng.

## Important Notes for Old Hardware
- Cloud STT is used because local models (Whisper tiny/base) are too slow on Core 2 Duo.
- When you upgrade your PC, we can switch to local/offline STT easily.
- Keep the script lightweight.

## Troubleshooting
- Mic not detected: Check `arecord -l` and install `alsa-utils` if needed.
- espeak-ng not speaking: `sudo apt install espeak-ng`
- Permission issues with audio: Add user to `audio` group.

## Next Level
We can add more advanced pexpect control or switch to faster STT providers later.