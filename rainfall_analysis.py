import pandas as pd
import numpy as  np

def load_data(filename):
    df=pd.read_csv(filename)
    
    return df
def analyze_rainfall(df):
    nairobi = df["Nairobi"].to_numpy()
    mombasa = df["Mombasa"].to_numpy()
    kisumu = df["Kisumu"].to_numpy()
    nakuru = df["Nakuru"].to_numpy()
    eldoret = df["Eldoret"].to_numpy()
    
    print("Average Rainfall:")
    print(f"Nairobi: {np.mean(nairobi):.2f} mm")
    print(f"Mombasa: {np.mean(mombasa):.2f} mm")
    print(f"Kisumu: {np.mean(kisumu):.2f} mm")
    print(f"Nakuru: {np.mean(nakuru):.2f} mm")
    print(f"Eldoret: {np.mean(eldoret):.2f} mm")
    
    county_names = ["Nairobi", "Kisumu", "Mombasa", "Nakuru", "Eldoret"] 
    all_counties = np.array([nairobi,kisumu, mombasa, nakuru, eldoret])
    county_index = np.argmax(all_counties) // all_counties.shape[1]
    

    highest_rainfall = np.max(all_counties)
    print(f"County with Highest Rainfall: {county_names[county_index]}") 
    print(f"Highest Rainfall: {highest_rainfall:.2f} mm")
    
    above_average_days = np.sum(nairobi > np.mean(nairobi))
    print(f"Number of days with above average rainfall in Nairobi: {above_average_days}")
    
    
    
    x= np.arange(1,31)
    y = nairobi
    slope, intercept = np.polyfit(x, y, 1)
    
    if slope > 0:
        print("Nairobi is experiencing an increasing rainfall trend.")
    elif slope < 0:
        print("Nairobi is experiencing a decreasing rainfall trend.")
    
    

if __name__ == "__main__":    
    df = load_data("rainfall_analysis.csv")
    analyze_rainfall(df)