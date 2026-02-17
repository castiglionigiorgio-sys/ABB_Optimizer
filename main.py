from core.controller import ApplicationController


def main():
    controller = ApplicationController()
    controller.run_analysis("test.mod")


if __name__ == "__main__":
    main()
