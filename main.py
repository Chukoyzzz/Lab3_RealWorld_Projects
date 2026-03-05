SEED_NUM = 1
CONTROL_NUM = max(1, SEED_NUM)
FAVORITE_ARTIST = "KENDRICK LAMAR"


def compute_access_level():
    return CONTROL_NUM * 3 + len(FAVORITE_ARTIST)


def validate_access(level):
    threshold = CONTROL_NUM * 5
    
    if level >= threshold:
        return "ACCESS GRANTED"
    else:
        return "ACCESS DENIED"


def main():
    print("=== AUTHORIZATION SYSTEM ===")
    
    level = compute_access_level()
    decision = validate_access(level)
    
    print("CONTROL_NUM:", CONTROL_NUM)
    print("Artist Length:", len(FAVORITE_ARTIST))
    print("Access Level:", level)
    print("Final Decision:", decision)


if __name__ == "__main__":
    main()