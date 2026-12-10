def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    print("=== Garden Temperature ===")

    for val in ("25", "abc"):
        print("\nInput data is '", val, "'", sep="")
        try:
            temp = input_temperature(val)
            print("Temperature is now ", temp, "°C", sep="")
        except ValueError as err:
            print("Caught input_temperature error:", err, "\n")

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
