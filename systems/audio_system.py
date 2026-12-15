from .system import System
from components import singleton, GameState, Audio
from pyray import *
from components import Collectible
import texture_resources as tex


class AudioSystem(System):
    STATE_MUSIC = {
        GameState.MENU: tex.MAIN_OST_AUDIO,
        GameState.CREDITS: tex.MAIN_OST_AUDIO,
        GameState.INTRODUCTION: tex.MAIN_OST_AUDIO,
        GameState.PARK: tex.MAIN_OST_AUDIO,
        GameState.TOWN: tex.MAIN_OST_AUDIO,
        GameState.MAP: tex.MAIN_OST_AUDIO,
        GameState.PLAYGROUND: tex.MAIN_OST_AUDIO,
        GameState.SHOP: tex.SHOP_OST_AUDIO,
    }

    STATE_SOUND = {
        GameState.GAME_OVER: tex.GAME_OVER_AUDIO,
    }

    music: object
    music_file: str
    sounds: dict
    aliases: dict

    def __init__(self):
        self.music = None
        self.music_file = None
        self.sounds = {}
        self.aliases = {}

    def load(self):
        state_sound = self.STATE_SOUND.get(singleton.state)
        if state_sound is not None:
            self._play_sound(str(state_sound))

        music_file = self.STATE_MUSIC.get(singleton.state)
        music_file = str(music_file) if music_file is not None else None
        if music_file == self.music_file:
            return

        self._stop_music()
        if music_file is not None:
            self.music = load_music_stream(music_file)
            self.music_file = music_file
            play_music_stream(self.music)

    def update(self):
        for entity in singleton.state_data.entities:
            for audio in entity.get_components(Audio):
                if audio.should_play:
                    self._play_sound(audio.filename)
                    audio.should_play = False

        entities = singleton.state_data.entities
        entities[:] = [e for e in entities if not self._is_collected(e)]

        if self.music is not None:
            update_music_stream(self.music)

    def unload(self):
        for aliases in self.aliases.values():
            for alias in aliases:
                unload_sound_alias(alias)
        self.aliases.clear()
        for sound in self.sounds.values():
            unload_sound(sound)
        self.sounds.clear()

    def _is_collected(self, entity) -> bool:
        collectible = entity.get_component(Collectible)
        return collectible is not None and collectible.collected

    def _stop_music(self):
        if self.music is not None:
            stop_music_stream(self.music)
            unload_music_stream(self.music)
        self.music = None
        self.music_file = None

    def _play_sound(self, filename: str):
        if filename not in self.sounds:
            self.sounds[filename] = load_sound(filename)
            self.aliases[filename] = []

        for alias in self.aliases[filename]:
            if not is_sound_playing(alias):
                play_sound(alias)
                return

        alias = load_sound_alias(self.sounds[filename])
        self.aliases[filename].append(alias)
        play_sound(alias)
