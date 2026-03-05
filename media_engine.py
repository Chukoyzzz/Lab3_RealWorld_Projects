SEED_NUM = 1
CONTROL_NUM = max(1, SEED_NUM)
FAVORITE_ARTIST = "KENDRICK LAMAR"


def play_count_stream(limit):
    
    for i in range(limit):
        
        if i % 2 == 0:
            yield i * i


def run_stream():
    
    print("=== STREAMING MEDIA ENGINE ===")
    
    limit = CONTROL_NUM + len(FAVORITE_ARTIST)
    
    total = 0
    count = 0
    
    for value in play_count_stream(limit):
        
        print("Generated:", value)
        total = total + value
        count = count + 1
    
    print("Total Plays:", total)
    print("Records Processed:", count)


if __name__ == "__main__":
    run_stream()