from ex1 import (HealingCreatureFactory, TransformCreatureFactory,
                 HealCapability, TransformCapability)


def test_heal() -> None:
    factory_heal = HealingCreatureFactory()

    print("base:")
    sproutling = factory_heal.create_base()
    print(sproutling.describe())
    print(sproutling.attack())
    if isinstance(sproutling, HealCapability):
        print(sproutling.heal())

    print("evolved:")
    bloomelle = factory_heal.create_evolved()
    print(bloomelle.describe())
    print(bloomelle.attack())
    if isinstance(bloomelle, HealCapability):
        print(bloomelle.heal())


def test_transform() -> None:
    factory_transform = TransformCreatureFactory()

    print("base:")
    shiftling = factory_transform.create_base()
    print(shiftling.describe())
    print(shiftling.attack())
    if isinstance(shiftling, TransformCapability):
        print(shiftling.transform())
    print(shiftling.attack())
    if isinstance(shiftling, TransformCapability):
        print(shiftling.revert())

    print("evolved:")
    morphagon = factory_transform.create_evolved()
    print(morphagon.describe())
    print(morphagon.attack())
    if isinstance(morphagon, TransformCapability):
        print(morphagon.transform())
    print(morphagon.attack())
    if isinstance(morphagon, TransformCapability):
        print(morphagon.revert())


def main() -> None:
    for func, test in [(test_heal, "healing capability"),
                       (test_transform, "transform capability")]:
        print(f"Testing Creature with {test}")
        func()
        print()


if __name__ == "__main__":
    main()
