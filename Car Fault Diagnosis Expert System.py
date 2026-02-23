import tkinter as tk
from tkinter import messagebox

# ================== RULE ENGINE ==================
def diagnose(selected):

    # ---------- ENGINE STARTING ----------
    if {1, 2, 5}.issubset(selected):
        return "Severe Battery Failure", \
               "Battery is weak and electrical load is high.", \
               "High", \
               "Replace battery and check alternator."

    if {1, 2}.issubset(selected):
        return "Battery Failure", \
               "Battery cannot supply enough power.", \
               "Medium", \
               "Recharge battery or replace if old."

    if {1, 3}.issubset(selected):
        return "Fuel Empty", \
               "No fuel reaching engine.", \
               "Low", \
               "Refill fuel tank and check fuel gauge."

    if {1, 4}.issubset(selected):
        return "Starter Motor Failure", \
               "Starter motor not engaging.", \
               "High", \
               "Starter motor repair required."

    # ---------- OVERHEATING ----------
    if {6, 7, 8}.issubset(selected):
        return "Critical Cooling System Failure", \
               "Coolant loss with smoke detected.", \
               "Critical", \
               "STOP engine immediately and tow vehicle."

    if {6, 7}.issubset(selected):
        return "Coolant Leakage", \
               "Low coolant causing overheating.", \
               "High", \
               "Fix leak and refill coolant."

    if {6, 9}.issubset(selected):
        return "Cooling Fan Failure", \
               "Fan not operating during high temperature.", \
               "High", \
               "Repair cooling fan wiring or motor."

    if 6 in selected:
        return "Engine Overheating", \
               "Engine temperature exceeds safe limit.", \
               "High", \
               "Turn off engine and let it cool."

    # ---------- BRAKES ----------
    if {10, 11, 12}.issubset(selected):
        return "Complete Brake System Failure", \
               "Noise, soft pedal, and warning light detected.", \
               "Critical", \
               "DO NOT drive – immediate repair required."

    if {10, 11}.issubset(selected):
        return "Brake Pad Wear", \
               "Brake pads worn causing noise.", \
               "Medium", \
               "Replace brake pads soon."

    if 12 in selected:
        return "Brake Warning Alert", \
               "Brake system warning detected.", \
               "High", \
               "Brake inspection urgently required."

    # ---------- ENGINE PERFORMANCE ----------
    if {13, 14, 15}.issubset(selected):
        return "Major Combustion Problem", \
               "Misfire, rough idle, and low power.", \
               "High", \
               "Check spark plugs, injectors, and air filter."

    if {13, 14}.issubset(selected):
        return "Spark Plug Issue", \
               "Faulty spark plugs affecting acceleration.", \
               "Medium", \
               "Replace spark plugs."

    if {15, 16}.issubset(selected):
        return "Air Intake Problem", \
               "Blocked air supply causing stalling.", \
               "Medium", \
               "Clean or replace air filter."

    if 16 in selected:
        return "Engine Stalling", \
               "Engine shutting down unexpectedly.", \
               "High", \
               "Fuel and ignition check required."

    # ---------- EXHAUST & OIL ----------
    if {17, 21}.issubset(selected):
        return "Serious Engine Wear", \
               "Black and white smoke detected.", \
               "High", \
               "Engine overhaul inspection needed."

    if {17, 14}.issubset(selected):
        return "Fuel Mixture Problem", \
               "Rich fuel mixture reducing efficiency.", \
               "Medium", \
               "Engine tuning required."

    if 18 in selected:
        return "Oil Leakage / Burning", \
               "Engine oil burning or leaking.", \
               "High", \
               "Inspect seals and piston rings."

    # ---------- TRANSMISSION ----------
    if {19, 20}.issubset(selected):
        return "Transmission Failure", \
               "Gear slipping and delayed shifting.", \
               "High", \
               "Transmission service required."

    # ---------- STEERING & TYRES ----------
    if {22, 24}.issubset(selected):
        return "Wheel Alignment Issue", \
               "Steering vibration and car pulling.", \
               "Medium", \
               "Wheel alignment required."

    if {23, 24}.issubset(selected):
        return "Suspension Problem", \
               "Uneven tyre wear and pulling detected.", \
               "Medium", \
               "Inspect suspension and tyres."

    # ---------- MULTI SYSTEM ----------
    if len(selected) >= 6:
        return "Multiple System Failure", \
               "Several vehicle systems affected.", \
               "Critical", \
               "STOP vehicle and consult expert."

    return "Unknown Issue", \
           "Symptoms do not exactly match stored rules.", \
           "Unknown", \
           "Consult professional mechanic."


# ================== GUI ==================
root = tk.Tk()
root.title("Car Fault Diagnosis Expert System")
root.geometry("760x820")

tk.Label(root, text="Car Fault Diagnosis Expert System",
         font=("Arial", 18, "bold")).pack(pady=10)

tk.Label(root, text="Select all symptoms you are experiencing:",
         font=("Arial", 12)).pack()

main_frame = tk.Frame(root)
main_frame.pack(pady=10)

left_frame = tk.Frame(main_frame)
left_frame.grid(row=0, column=0, padx=30, sticky="nw")

right_frame = tk.Frame(main_frame)
right_frame.grid(row=0, column=1, padx=30, sticky="nw")

# ================== 24 SYMPTOMS ==================
symptoms = {
    1: "Engine not starting",
    2: "Battery warning light ON",
    3: "No fuel",
    4: "Clicking sound while starting",
    5: "Dim headlights",
    6: "Engine overheating",
    7: "Coolant level low",
    8: "Smoke from engine",
    9: "Cooling fan not working",
    10: "Brake noise",
    11: "Brake pedal soft",
    12: "Warning light ON",
    13: "Engine misfiring",
    14: "Poor acceleration",
    15: "Rough engine idle",
    16: "Engine stalling",
    17: "Black smoke from exhaust",
    18: "Oil leaking / burning",
    19: "Gear slipping",
    20: "Delayed gear shifting",
    21: "White smoke from exhaust",
    22: "Steering vibration",
    23: "Uneven tyre wear",
    24: "Car pulling to one side"
}

vars = {}

items = list(symptoms.items())
for key, value in items[:12]:
    v = tk.IntVar()
    tk.Checkbutton(left_frame, text=f"{key}. {value}", variable=v).pack(anchor="w")
    vars[key] = v

for key, value in items[12:]:
    v = tk.IntVar()
    tk.Checkbutton(right_frame, text=f"{key}. {value}", variable=v).pack(anchor="w")
    vars[key] = v

result_box = tk.Label(root, text="", font=("Arial", 11),
                      justify="left", relief="solid", padx=10, pady=10)
result_box.pack(padx=20, pady=20, fill="x")

def diagnose_car():
    selected = {k for k, v in vars.items() if v.get() == 1}

    if not selected:
        messagebox.showwarning("Warning", "Please select at least one symptom.")
        return

    fault, cause, severity, advice = diagnose(selected)

    result_box.config(
        text=f"Fault     : {fault}\n\n"
             f"Cause     : {cause}\n\n"
             f"Severity  : {severity}\n\n"
             f"Advice    : {advice}"
    )

tk.Button(root, text="Diagnose Your Car",
          font=("Arial", 12, "bold"),
          bg="black", fg="white",
          width=25,
          command=diagnose_car).pack(pady=10)

root.mainloop()
