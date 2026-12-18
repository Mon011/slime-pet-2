from config import BASE_DIR

ASSETS = BASE_DIR / "assets"

### TEXTURES ###

MAIN_MENU_BACKGROUND = str(ASSETS / "backgrounds" / "main-menu.png")
MAP_BACKGROUND = str(ASSETS / "backgrounds" / "map-scene.png")
PARK_BACKGROUND = str(ASSETS / "backgrounds" / "park-scene.png")
SHOP_BACKGROUND = str(ASSETS / "backgrounds" / "shop-scene.png")
TOWN_BACKGROUND = str(ASSETS / "backgrounds" / "town-scene.png")

BANNER = str(ASSETS / "banner.png")

HEALTH_BAR_LOGO = str(ASSETS / "bar" / "health_bar_logo.png")
HUNGER_BAR_LOGO = str(ASSETS / "bar" / "hunger_bar_logo.png")
MONEY_BAR = str(ASSETS / "bar" / "money_bar.png")
PROGRESS_BAR = str(ASSETS / "bar" / "progress_bar.png")

BACK_BUTTON = str(ASSETS / "buttons" / "back-button.png")
CREDITS_BUTTON = str(ASSETS / "buttons" / "credits-button.png")
EXIT_BUTTON = str(ASSETS / "buttons" / "exit-button.png")
MAP_BUTTON = str(ASSETS / "buttons" / "map-button.png")
PARK_BUTTON = str(ASSETS / "buttons" / "park-button.png")
PLAY_BUTTON = str(ASSETS / "buttons" / "play-button.png")
PLAYLAND_MAP_BUTTON = str(ASSETS / "buttons" / "playland-map-button.png")
SHOP_MAP_BUTTON = str(ASSETS / "buttons" / "shop-map-button.png")
TOWN_BUTTON = str(ASSETS / "buttons" / "town-button.png")

SLIME_SPRITE = str(ASSETS / "entities" / "slime" / "static" / "sprite-main.png")
SLIME_ANIMATION = str(
    ASSETS / "entities" / "slime" / "animations" / "slime-pet-anim-1.png"
)
SLIME_WHEELCHAIR_ANIMATION = str(
    ASSETS / "entities" / "slime" / "animations" / "slime-wheelchair.png"
)

TUBE = str(ASSETS / "entities" / "tube" / "tube.png")

COIN = str(ASSETS / "entities" / "coin.png")
CHEST = str(ASSETS / "entities" / "chest.png")

ITEMS = ASSETS / "items"


def item_sprite(sprite_name: str) -> str:
    return str(ITEMS / sprite_name)


### AUDIO ###

MAIN_OST_AUDIO = ASSETS / "audio" / "main-ost.mp3"
SHOP_OST_AUDIO = ASSETS / "audio" / "shop-ost.mp3"
GUNSHOT_AUDIO = ASSETS / "audio" / "gunshot.mp3"
COIN_AUDIO = ASSETS / "audio" / "coin.mp3"
JUMP_AUDIO = ASSETS / "audio" / "jump.mp3"
GAME_OVER_AUDIO = ASSETS / "audio" / "game_over.mp3"
