"""One calm status line for a 3 a.m. outage."""

STATUS = "Investigating"
ETA = "next update in 30 minutes"


def line() -> str:
    return (
        f"{STATUS}: some requests are failing right now; the team is on it, "
        f"no data is lost, {ETA}."
    )


if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line() + "\n")
