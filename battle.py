from ex0 import FlameFactory, AquaFactory


def test_factory_fire() -> None:
    factory_flame = FlameFactory()

    flameling = factory_flame.create_base()
    print(flameling.describe())
    print(flameling.attack())

    pyrodon = factory_flame.create_evolved()
    print(pyrodon.describe())
    print(pyrodon.attack())


def test_factory_aqua() -> None:
    factory_aqua = AquaFactory()

    aquahub = factory_aqua.create_base()
    print(aquahub.describe())
    print(aquahub.attack())

    torragon = factory_aqua.create_evolved()
    print(torragon.describe())
    print(torragon.attack())


def battle() -> None:
    factory_flame = FlameFactory()
    factory_aqua = AquaFactory()

    opponent_flame = factory_flame.create_base()
    opponent_aqua = factory_aqua.create_base()

    print(opponent_flame.describe() + "\nvs.\n" + opponent_aqua.describe())
    print("fight!")
    print(opponent_flame.attack())
    print(opponent_aqua.attack())


def main() -> None:
    for func, test in [(test_factory_fire, "factory"),
                       (test_factory_aqua, "factory"),
                       (battle, "battle")]:
        print(f"Testing {test}")
        func()
        print()


if __name__ == "__main__":
    main()
