def input_temperature(temp_str: str) -> int:
    temp = int(temp_str)
    if temp > 40:
        raise ValueError(str(temp) + "°C is too hot for plants (max 40°C)")
    if temp < 0:
        raise ValueError(str(temp) + "°C is too cold for plants (min 0°C)")
    return temp


def test_temperature() -> None:
    print("=== Garden Temperature ===")

    for val in ("25", "abc", "100", "-50"):
        print("\nInput data is '", val, "'", sep="")
        try:
            temp = input_temperature(val)
            print("Temperature is now ", temp, "°C", sep="")
        except ValueError as err:
            print("Caught input_temperature error:", err, "\n")

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
