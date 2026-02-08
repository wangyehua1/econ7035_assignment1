import sys
import pandas as pd

def  main(input1, input2, output):
    df1 = pd.read_csv(input1)
    df2 = pd.read_csv(input2)

    df_merged = pd.merge(df1,df2,left_on="respondent_id",right_on="id",how="inner")
    #inner 表示只有都存在的编号才保留下来
    df_merged = df_merged.drop(columns = ["id"]).rename(columns={"respondent_id": "respondent_id"})

    df_cleaned = df_merged.dropna()
    #删除缺失

    df_cleaned = df_cleaned[~df_cleaned["job"].str.contains("insurance", case=False, na=False)]
    #删除job列含'insurance'/'Insurance'的行

    df_cleaned.to_csv(output,index= False)

    print(df_cleaned.shape)

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python3 clean.py input1 input2 output")
        sys.exit(1)
    main(sys.argv[1], sys.argv[2], sys.argv[3])