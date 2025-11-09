import numpy as np

def predict_ice_cream_flavors(days=7):
    mood_transition = np.array([
        [0.70, 0.20, 0.10],
        [0.30, 0.40, 0.30],
        [0.40, 0.30, 0.30]
    ])
    flavor_pref = np.array([
        [0.70, 0.20, 0.10],
        [0.30, 0.40, 0.30],
        [0.40, 0.30, 0.30]
    ])
    flavors = ['Chocolate', 'Vanilla', 'Strawberry']
    moods = ['Good', 'Neutral', 'Bad']
    mood_probs = np.array([1.0, 0.0, 0.0])
    
    print("🍦 John's Ice Cream Predictions 🍦\n")
    print(f"{'Day':<4} {'Mood Distribution':<35} {'Most Likely Flavor'}")
    print("-" * 65)
    
    for day in range(days):
        flavor_probs = mood_probs @ flavor_pref
        best_flavor = flavors[np.argmax(flavor_probs)]
        mood_str = ", ".join([f"{moods[i][0]}: {p:.3f}" for i, p in enumerate(mood_probs)])
        print(f"{day:<4} {mood_str:<35} {best_flavor}")
        mood_probs = mood_probs @ mood_transition

if __name__ == "__main__":
    predict_ice_cream_flavors(7)