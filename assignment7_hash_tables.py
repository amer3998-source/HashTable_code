# Assignment 7: Hash Tables and Applications

# ==============================
# 1. HASH FUNCTIONS
# ==============================

# Poor hash function (causes clustering)
def poor_hash(key, size):
    return key % 5  # very small range → collisions

# Good hash function
def good_hash(key, size):
    return hash(key) % size


# ==============================
# 2. DIRECT ADDRESS TABLE
# ==============================

class DirectAddressTable:
    def __init__(self, size):
        self.table = [None] * size

    def insert(self, key, value):
        self.table[key] = value

    def search(self, key):
        return self.table[key]

    def delete(self, key):
        self.table[key] = None


# ==============================
# 3. SEPARATE CHAINING
# ==============================

class HashTableChaining:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]

    def insert(self, key, value):
        index = good_hash(key, self.size)
        self.table[index].append((key, value))

    def search(self, key):
        index = good_hash(key, self.size)
        for k, v in self.table[index]:
            if k == key:
                return v
        return None

    def display(self):
        for i, bucket in enumerate(self.table):
            print(f"Index {i}: {bucket}")


# ==============================
# 4. OPEN ADDRESSING (LINEAR PROBING)
# ==============================

class HashTableOpenAddressing:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size

    def insert(self, key, value):
        index = good_hash(key, self.size)

        start_index = index
        while self.table[index] is not None:
            index = (index + 1) % self.size
            if index == start_index:
                print("Hash table is full!")
                return

        self.table[index] = (key, value)

    def search(self, key):
        index = good_hash(key, self.size)

        start_index = index
        while self.table[index] is not None:
            if self.table[index][0] == key:
                return self.table[index][1]

            index = (index + 1) % self.size
            if index == start_index:
                break

        return None

    def display(self):
        for i, item in enumerate(self.table):
            print(f"Index {i}: {item}")


# ==============================
# 5. PERFORMANCE DEMONSTRATION
# ==============================

def test_hash_tables():
    print("\n=== Separate Chaining Example ===")
    chaining = HashTableChaining(5)

    keys = [10, 20, 30, 25, 35]  # likely collisions
    for k in keys:
        chaining.insert(k, f"Value{k}")

    chaining.display()

    print("\nSearch key 25:", chaining.search(25))

    print("\n=== Open Addressing Example ===")
    open_addr = HashTableOpenAddressing(5)

    for k in keys:
        open_addr.insert(k, f"Value{k}")

    open_addr.display()

    print("\nSearch key 25:", open_addr.search(25))


# ==============================
# 6. LOAD FACTOR ANALYSIS
# ==============================

def load_factor(n, size):
    return n / size


# ==============================
# MAIN EXECUTION
# ==============================

if __name__ == "__main__":
    test_hash_tables()

    print("\n=== Load Factor Example ===")
    n = 5   # elements
    size = 10
    print("Load factor:", load_factor(n, size))
