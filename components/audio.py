from .component import Component
from pathlib import Path


class Audio(Component):
    filename: str
    trigger: str
    should_play: bool

    def __init__(self, filename: Path, trigger: str = None, autoplay: bool = False):
        self.filename = str(filename)
        self.trigger = trigger
        self.should_play = autoplay

    def play(self):
        self.should_play = True


def trigger_audio(entity, trigger: str):
    for audio in entity.get_components(Audio):
        if audio.trigger == trigger:
            audio.play()
