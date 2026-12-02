# Experiment 2: Tower of Hanoi

moves = 0

def tower_of_hanoi(n, source, auxiliary, destination):
    """Move n disks from source to destination using auxiliary."""
    global moves
    if n == 1:
        moves += 1
        print(f"Move disk 1 from {source} to {destination}")
        return
    tower_of_hanoi(n - 1, source, destination, auxiliary)
    moves += 1
    print(f"Move disk {n} from {source} to {destination}")
    tower_of_hanoi(n - 1, auxiliary, source, destination)

n = 4
print(f"Tower of Hanoi with {n} disks:")
tower_of_hanoi(n, 'A', 'B', 'C')
print(f"Total number of moves = {moves} (2^{n} - 1 = {2**n - 1})")
