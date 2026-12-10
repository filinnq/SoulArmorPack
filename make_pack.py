import os
import json
import zipfile
from PIL import Image

PACK_DIR = "SoulArmorPack"

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

SKY_PALETTE = {
    '.': (0, 0, 0, 0),
    'O': (138, 92, 18, 255),
    'G': (245, 194, 46, 255),
    'L': (255, 240, 130, 255),
    'W': (245, 250, 255, 255),
    'S': (195, 215, 235, 255),
    'C': (95, 215, 255, 255),
    'B': (230, 250, 255, 255),
}

LICH_PALETTE = {
    '.': (0, 0, 0, 0),
    'O': (18, 22, 32, 255),
    'D': (38, 46, 66, 255),
    'M': (64, 78, 108, 255),
    'H': (110, 132, 170, 255),
    'I': (50, 225, 255, 255),
    'B': (175, 248, 255, 255),
    'K': (205, 215, 230, 255),
}

TEXTURES = {
    "sky_helmet": (SKY_PALETTE, [
        "................",
        "W...OOOOOOOO...W",
        "WS.OGGGGGGGGO.SW",
        ".WSOGLLGGLLGOSW.",
        ".WOGGGGCCGGGGO..",
        "..OGGGGGGGGGGO..",
        "..OGGO....OGGO..",
        "..OGGO....OGGO..",
        "..OOO......OOO..",
        "................",
        "................",
        "................",
        "................",
        "................",
        "................",
        "................",
    ]),
    "sky_chestplate": (SKY_PALETTE, [
        "................",
        ".OOO........OOO.",
        "OGGGO......OGGGO",
        "OGLGGOOOOOOGGLGO",
        "OGGGGGGGGGGGGGGO",
        ".OGGGGGCCGGGGGO.",
        ".OGGGGCBBCGGGGO.",
        "..OGGGGCCGGGGO..",
        "..OGGLLGGLLGGO..",
        "..OGGGGGGGGGGO..",
        "..OGGGGGGGGGGO..",
        "...OGGGGGGGGO...",
        "....OOOOOOOO....",
        "................",
        "................",
        "................",
    ]),
    "sky_leggings": (SKY_PALETTE, [
        "................",
        "..OOOOOOOOOOOO..",
        "..OGGGGGGGGGGO..",
        "..OGGLLCCLLGGO..",
        "..OGGGGGGGGGGO..",
        "..OGGGGOOOGGGO..",
        "..OGGGO..OGGGO..",
        "..OGGGO..OGGGO..",
        "..OGGGO..OGGGO..",
        "..OGLGO..OGLGO..",
        "..OGGGO..OGGGO..",
        "..OGGGO..OGGGO..",
        "...OOO....OOO...",
        "................",
        "................",
        "................",
    ]),
    "sky_boots": (SKY_PALETTE, [
        "................",
        "................",
        "................",
        "................",
        "................",
        "W..OOOO..OOOO..W",
        "WSOGGGO..OGGGOSW",
        ".WOGLGO..OGLGOW.",
        ".OGGGGO..OGGGGO.",
        "OGGGGGO..OGGGGGO",
        "OGGGGGO..OGGGGGO",
        "OOOOOOO..OOOOOOO",
        "................",
        "................",
        "................",
        "................",
    ]),
    "soul_helmet": (LICH_PALETTE, [
        "K..............K",
        "KO..OOOOOOOO..OK",
        "KMOODMMMMMMDOOMK",
        ".MODMHHMMHHMDOM.",
        ".MODMMMMMMMMDOM.",
        ".MODMIIKKIIMDOM.",
        ".MODMBBKKBBMDOM.",
        "..OMDO....ODMO..",
        "..OMO......OMO..",
        "................",
        "................",
        "................",
        "................",
        "................",
        "................",
        "................",
    ]),
    "soul_chestplate": (LICH_PALETTE, [
        "K..............K",
        "KMO..........OMK",
        "OMMMO......OMMMO",
        "OMHMMOOOOOOMMHMO",
        "OMMMMMMMMMMMMMMO",
        ".OMDMMMIIMMMDMO.",
        ".OMDMMIBBIMMDMO.",
        "..OMDMMIIMMDMO..",
        "..OMDHHMMHHDMO..",
        "..OMDMMMMMMDMO..",
        "..OMDMMMMMMDMO..",
        "...OMDMMMMDMO...",
        "....OOOOOOOO....",
        "................",
        "................",
        "................",
    ]),
    "soul_leggings": (LICH_PALETTE, [
        "................",
        "..OOOOOOOOOOOO..",
        "..OMMMMMMMMMMO..",
        "..OMDHHKKHHDMO..",
        "..OMDMMIIMMDMO..",
        "..OMDMDOODMDMO..",
        "..OMDMO..OMDMO..",
        "K.OMDMO..OMDMO.K",
        ".KOMDMO..OMDMO.K",
        "..OMHMO..OMHMO..",
        "..OMDMO..OMDMO..",
        "..OMDMO..OMDMO..",
        "...OOO....OOO...",
        "................",
        "................",
        "................",
    ]),
    "soul_boots": (LICH_PALETTE, [
        "................",
        "................",
        "................",
        "................",
        "................",
        "K..OOOO..OOOO..K",
        "KMOMDMO..OMDMOMK",
        ".MOMHMO..OMHMOM.",
        ".OMMMMO..OMMMMO.",
        "OMIMMMO..OMMMIMO",
        "OMMMMMO..OMMMMMO",
        "OOOOOOO..OOOOOOO",
        "................",
        "................",
        "................",
        "................",
    ]),
}

def draw_texture(path, palette, rows):
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    pixels = img.load()
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            pixels[x, y] = palette.get(ch, (0, 0, 0, 0))
    img.save(path)

def write_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def main():
    tex_dir = os.path.join(PACK_DIR, "assets", "soularmor", "textures", "item")
    model_dir = os.path.join(PACK_DIR, "assets", "soularmor", "models", "item")
    items_dir = os.path.join(PACK_DIR, "assets", "minecraft", "items")

    ensure_dir(tex_dir)
    ensure_dir(model_dir)
    ensure_dir(items_dir)

    write_json(os.path.join(PACK_DIR, "pack.mcmeta"), {
        "pack": {
            "pack_format": 46,
            "supported_formats": {"min_inclusive": 34, "max_inclusive": 99},
            "description": "§6Небесная броня §7и §9Броня души (Король Лич)"
        }
    })

    for name, (palette, rows) in TEXTURES.items():
        draw_texture(os.path.join(tex_dir, f"{name}.png"), palette, rows)
        write_json(os.path.join(model_dir, f"{name}.json"), {
            "parent": "minecraft:item/generated",
            "textures": {
                "layer0": f"soularmor:item/{name}"
            }
        })

    parts = [
        ("netherite_helmet", "Небесный шлем", "sky_helmet", "Шлем души", "soul_helmet"),
        ("netherite_chestplate", "Небесный нагрудник", "sky_chestplate", "Нагрудник души", "soul_chestplate"),
        ("netherite_leggings", "Небесные поножи", "sky_leggings", "Поножи души", "soul_leggings"),
        ("netherite_boots", "Небесные ботинки", "sky_boots", "Ботинки души", "soul_boots"),
    ]

    for vanilla_item, sky_name, sky_model, soul_name, soul_model in parts:
        write_json(os.path.join(items_dir, f"{vanilla_item}.json"), {
            "model": {
                "type": "minecraft:select",
                "property": "minecraft:component",
                "component": "minecraft:custom_name",
                "cases": [
                    {
                        "when": [
                            sky_name,
                            {"text": sky_name, "color": "gold", "bold": True, "italic": False},
                            {"text": sky_name, "color": "gold", "bold": True}
                        ],
                        "model": {
                            "type": "minecraft:model",
                            "model": f"soularmor:item/{sky_model}"
                        }
                    },
                    {
                        "when": [
                            soul_name,
                            {"text": soul_name, "color": "blue", "bold": True, "italic": False},
                            {"text": soul_name, "color": "blue", "bold": True}
                        ],
                        "model": {
                            "type": "minecraft:model",
                            "model": f"soularmor:item/{soul_model}"
                        }
                    }
                ],
                "fallback": {
                    "type": "minecraft:model",
                    "model": f"minecraft:item/{vanilla_item}"
                }
            }
        })

    zip_name = "SoulArmorPack.zip"
    with zipfile.ZipFile(zip_name, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, _, files in os.walk(PACK_DIR):
            for file in files:
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, PACK_DIR)
                zf.write(full_path, rel_path)

    print("Готово! Ресурспак сохранён в SoulArmorPack.zip")

if __name__ == "__main__":
    main()
