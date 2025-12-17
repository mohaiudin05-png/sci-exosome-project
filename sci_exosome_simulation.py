import csv
import random
import matplotlib.pyplot as plt

# CONFIGURATION
# SCI causes high levels of pro-inflammatory cytokines
CYTOKINE_THRESHOLDS = {
    "TNF_alpha_High": 300,  # pg/mL
    "IL_6_High": 250        # pg/mL
}
FILENAME = "sci_patient_data.csv"


def generate_mock_data(filename, num_patients=20):

    # This generates the CSV file with simulated Pre-Treatment patient data.

    headers = ["Patient_ID", "Group", "TNF_alpha_Pre", "IL_6_Pre"]

    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(headers)

        for i in range(1, num_patients + 1):
            group = "NSC-Exo" if i > 10 else "Control"
            # This completely randomize high initial inflammation levels
            tnf = random.randint(350, 600)
            il6 = random.randint(300, 550)
            writer.writerow([f"P_{i:03d}", group, tnf, il6])

    print(
        f"-> Generated mock data for {num_patients} patients in '{filename}'.")


def load_data(filename):

    # This reads patient data from CSV into a List of Dictionaries.

    data = []
    try:
        with open(filename, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Convert numeric strings to integers
                row["TNF_alpha_Pre"] = int(row["TNF_alpha_Pre"])
                row["IL_6_Pre"] = int(row["IL_6_Pre"])
                data.append(row)
    except FileNotFoundError:
        print("Error: File not found. Please run data generation first.")
    except ValueError:
        print("Error: Corrupt data format found.")

    return data


def apply_treatment(patient_list):

    # This applies the effect of NSC-Exosomes.

    results = []

    for patient in patient_list:
        # Avoiding overwriting original data
        new_record = patient.copy()

        if patient["Group"] == "NSC-Exo":
            # Our project suggests reduction
            reduction_factor_tnf = random.uniform(0.4, 0.6)
            reduction_factor_il6 = random.uniform(0.35, 0.55)

            new_record["TNF_alpha_Post"] = int(
                patient["TNF_alpha_Pre"] * (1 - reduction_factor_tnf))
            new_record["IL_6_Post"] = int(
                patient["IL_6_Pre"] * (1 - reduction_factor_il6))
            new_record["Outcome"] = "Recovery"

        else:
            # CInflammation remains high or increases slightly for Control group
            variation = random.uniform(0.9, 1.1)
            new_record["TNF_alpha_Post"] = int(
                patient["TNF_alpha_Pre"] * variation)
            new_record["IL_6_Post"] = int(patient["IL_6_Pre"] * variation)
            new_record["Outcome"] = "Chronic Inflammation"

        results.append(new_record)

    return results


def visualize_results(treated_data):

    # Creating a bar chart comparing the Pre vs Post treatment levels.
    # Filter for just the NSC-Exo group for the graph
    exo_group = [p for p in treated_data if p["Group"] == "NSC-Exo"]

    ids = [p["Patient_ID"] for p in exo_group]
    tnf_pre = [p["TNF_alpha_Pre"] for p in exo_group]
    tnf_post = [p["TNF_alpha_Post"] for p in exo_group]

    x = range(len(ids))
    width = 0.35

    plt.figure(figsize=(10, 6))
    plt.bar([i - width/2 for i in x], tnf_pre, width,
            label='Pre-Treatment (Acute SCI)', color='red')
    plt.bar([i + width/2 for i in x], tnf_post, width,
            label='Post-NSC-Exo Treatment', color='green')

    plt.xlabel('Patient ID')
    plt.ylabel('TNF-α Levels (pg/mL)')
    plt.title('Effect of NSC-Exosomes on Neuroinflammation (TNF-α Reduction)')
    plt.xticks(x, ids, rotation=45)
    plt.legend()
    plt.tight_layout()

    # To save the graph
    plt.savefig("exosome_treatment_results.png")
    print("-> Graph saved as 'exosome_treatment_results.png'.")
    plt.show()


def main():
    print("--- NSC-Exosome Therapy Simulation ---")

    # dummy file
    generate_mock_data(FILENAME)

    # data loading
    raw_data = load_data(FILENAME)

    # data processing
    processed_data = apply_treatment(raw_data)

    # Output text
    print("\nSimulation Results:")
    print(f"{'ID':<8} {'Group':<10} {'Pre-TNF':<10} {'Post-TNF':<10} {'Outcome'}")
    print("-" * 55)
    for p in processed_data[:10]:  # Print first 10 for brevity
        print(f"{p['Patient_ID']:<8} {p['Group']:<10} {p['TNF_alpha_Pre']:<10} {p['TNF_alpha_Post']:<10} {p['Outcome']}")

    visualize_results(processed_data)


if __name__ == "__main__":
    main()
