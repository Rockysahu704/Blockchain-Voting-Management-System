import hashlib
import time

class Block:
    def __init__(self, index, transactions, previous_hash):
        self.index = index
        self.timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        self.transactions = transactions # list of dicts: {voter_id, candidate_id}
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = f"{self.index}{self.timestamp}{self.transactions}{self.previous_hash}"
        return hashlib.sha256(block_string.encode()).hexdigest()
    
class Blockchain:
        def __init__(self):
            self.chain = [self.create_genesis_block()]
            self.pending_transactions = [] # store uncommitted votes
        def create_genesis_block(self):
            return Block(0,"Genesis Block", "0")
        def get_latest_block(self):
            return self.chain[-1]
        def add_transaction(self, transaction):
            self.pending_transactions.append(transaction)
            self.mine_pending_transactions()
        def mine_pending_transactions(self):
            previous_hash = self.get_latest_block().hash
            new_block = Block(len(self.chain), self.pending_transactions, previous_hash)
            self.chain.append(new_block)
            self.pending_transactions = []
        def is_chain_valid(self):
            for i in range(1, len(self.chain)):
                current = self.chain[i]
                previous = self.chain[i - 1]

                if current.hash != current.calculate_hash():
                    print("Block hash mismatch detected!")
                    return False
                if current.previous_hash != previous.hash:
                    print("Previous block hash mismatch detected!")
                    return False
            return True
        def print_chain(self):
            for block in self.chain:
                print("\n----------------------------------")
                print(f"Block Index: {block.index}")
                print(f"Timestamp: {block.timestamp}")
                print(f"Transactions: {block.transactions}")
                print(f"Previous Hash: {block.previous_hash}")
                print(f"Current Hash: {block.hash}")
                print("----------------------------------")

# ---------------- Voting Management System ---------------- #
class VotingSystem:
    def __init__(self):
        self.blockchain = Blockchain()
        self.voters = {}      # voter_id -> {name, has_voted}
        self.candidates = {}  # candidate_id -> name

    def add_candidate(self):
        candidate_id = input("Enter Candidate ID: ").strip()
        if candidate_id in self.candidates:
            print("⚠️ Candidate ID already exists!")
            return
        name = input("Enter Candidate Name: ").strip()
        self.candidates[candidate_id] = name
        print(f"✅ Candidate '{name}' added successfully!")

    def add_voter(self):
        voter_id = input("Enter Voter ID: ").strip()
        if voter_id in self.voters:
            print("⚠️ Voter ID already exists!")
            return
        name = input("Enter Voter Name: ").strip()
        self.voters[voter_id] = {"name": name, "has_voted": False}
        print(f"✅ Voter '{name}' added successfully!")

    def cast_vote(self):
        voter_id = input("Enter your Voter ID: ").strip()
        if voter_id not in self.voters:
            print("⚠️ Voter not found!")
            return
        if self.voters[voter_id]["has_voted"]:
            print("⚠️ You have already voted!")
            return

        print("\nAvailable Candidates:")
        for cid, name in self.candidates.items():
            print(f"{cid} -> {name}")

        candidate_id = input("Enter Candidate ID to vote for: ").strip()
        if candidate_id not in self.candidates:
            print("⚠️ Invalid Candidate ID!")
            return

        transaction = {
            "voter_id": voter_id,
            "candidate_id": candidate_id,
            "candidate_name": self.candidates[candidate_id],
        }

        self.blockchain.add_transaction(transaction)
        self.voters[voter_id]["has_voted"] = True
        print(f"🗳️ Vote cast successfully for '{self.candidates[candidate_id]}'!")

    def validate_chain(self):
        if self.blockchain.is_chain_valid():
            print("✅ Blockchain is valid.")
        else:
            print("❌ Blockchain has been tampered with!")

    def print_blockchain(self):
        self.blockchain.print_chain()


# ---------------- Main Menu Loop ---------------- #
def main():
    system = VotingSystem()

    while True:
        print("\n=== 🗳️ Voting Management System ===")
        print("1. Add Candidate")
        print("2. Add Voter")
        print("3. Cast Vote")
        print("4. Print Blockchain")
        print("5. Validate Blockchain")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            system.add_candidate()
        elif choice == "2":
            system.add_voter()
        elif choice == "3":
            system.cast_vote()
        elif choice == "4":
            system.print_blockchain()
        elif choice == "5":
            system.validate_chain()
        elif choice == "6":
            print("👋 Exiting... Thank you for using the system.")
            break
        else:
            print("⚠️ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

