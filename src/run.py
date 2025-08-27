from src.agent.autotest_agent import AutotestAgent
from src.config import CONFIG


def main():
    agent = AutotestAgent()
    agent.run()
    print("Final cost: $", CONFIG.total_cost)
    print("Final cost time: ", CONFIG.total_cost_time)


if __name__ == "__main__":
    main()
