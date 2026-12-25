import pandas as pd

def load_data(file_name):
  data=read_csv(filename)
  return data

def main():
  print("Parkinson's Voice Analysis")
  print("This project explores voice measurements using Python.")
  print("It is an educational analysis, not a diagnostic tool!")
  data=load_data("parkinsons.data")
  print(data.head())
  
if __name__ == '__main__':
  main()
