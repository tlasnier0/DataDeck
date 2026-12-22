from ex0.creature import Creature
from ex0.factory import CreatureFactory
from ex0 import FlameFactory, AquaFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import (StrategyError, BattleStrategy,
                 NormalStrategy, AggressiveStrategy, DefensiveStrategy)


def tournament(opponents: list[tuple[CreatureFactory,
                                     BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved\n")
    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            opponents1 = opponents[i][0].create_base()
            opponents2 = opponents[j][0].create_base()
            try:
                battle((opponents1, opponents[i][1]),
                       (opponents2, opponents[j][1]))
            except StrategyError as e:
                print("Battle error, aborting tournament:", e, end="\n\n")
                return


def battle(opponent1: tuple[Creature, BattleStrategy],
           Opponent2: tuple[Creature, BattleStrategy]) -> None:
    print("* Battle *")
    creature1, strategy1 = opponent1
    creature2, strategy2 = Opponent2
    print(creature1.describe() + "\nvs.\n" + creature2.describe())
    print("now fight!")
    strategy1.act(creature1)
    strategy2.act(creature2)
    print()


def main() -> None:
    print("Tournament 0 (basic)")
    print("[ (Flameling+Normal), (Healing+Defensive) ]")
    tournament([(FlameFactory(), NormalStrategy()),
                (HealingCreatureFactory(), DefensiveStrategy())])

    print("Tournament 1 (error)")
    print("[ (Flameling+Aggressive), (Healing+Defensive) ]")
    tournament([(FlameFactory(), AggressiveStrategy()),
                (HealingCreatureFactory(), DefensiveStrategy())])

    print("Tournament 2 (multiple)")
    print("[ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
    tournament([(AquaFactory(), NormalStrategy()),
                (HealingCreatureFactory(), DefensiveStrategy()),
                (TransformCreatureFactory(), AggressiveStrategy())])


if __name__ == "__main__":
    main()
