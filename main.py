import os

# Bold, checkable 2027 prediction: one line only.
LINE = "By end of 2027, autonomous AI agents will hold over 1% of all Bitcoin and execute 25% of on-chain transactions."

def main():
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
