LINE = (
    "Smart lock won't accept my birthday code since I lied about my age "
    "and it now thinks I'm nine"
)


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
