from core.engine import GameEngine
from scenes.title import TitleScene

def main():
    engine = GameEngine()
    engine.change_scene(TitleScene(engine))
    engine.run()

if __name__ == "__main__":
    main()
