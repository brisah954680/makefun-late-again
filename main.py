# looping street signs wave at passing headlights
import os

TEXT = "My GPS rerouted me through my own neighborhood so many times I waved at myself twice."


# familiar corner store appears for the third time
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


# rearview mirror returns a familiar wave
if __name__ == "__main__":
    main()
