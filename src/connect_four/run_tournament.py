""" Run a tournament between all agents and print the results"""
from connect_four.agents import RandomAgent, HeuristicAgent, MinimaxAgent
from connect_four.tournament import run_match

GAMES = 100

def main():
    """ Play matches and print result table"""
    matchups = [
        (HeuristicAgent(), RandomAgent(seed=1)),
        (MinimaxAgent(depth=4),RandomAgent(seed=2)),
        (MinimaxAgent(depth=4), HeuristicAgent())
    ]

    print(f"Each matchup: {GAMES} games, players take turns going first.")
    print()
    print(f"{'Matchup':<25}{'Wins':>6}{'Losses':>8}{'Draws':>7}")
    print("-" * 46)

    for matchup in matchups:
        agent_a = matchup[0]
        agent_b = matchup[1]
        results = run_match(agent_a, agent_b, GAMES)
        name = f"{agent_a.name} vs {agent_b.name}"
        print(f"{name:<25}{results['wins']:>6}{results['losses']:>8}{results['draws']:>7}")

        
if __name__ == "__main__":
    main()
 