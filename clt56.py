import pandas as pd

events = [
    "Dice Rolls", 
    "Website Clicks", 
    "Coin Flips", 
    "Income Data", 
    "Rainy Days"
]

classifications = [
    "Independent", 
    "Independent", 
    "Independent", 
    "Dependent", 
    "Dependent"
]

clt_event_map = pd.DataFrame({
    "Event": events,
    "Type": classifications
})

print(clt_event_map)