from db import get_connection
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

@st.cache_data
def get_games_data():
    conn = get_connection()
    with conn.cursor() as cursor:
        cursor.execute(f"SELECT * from video_games")
        result = cursor.fetchall()
        cols = [desc[0] for desc in cursor.description]

    return pd.DataFrame(result, columns=cols)

@st.cache_data     
def get_games_sales_data():
    conn = get_connection()
    with conn.cursor() as cursor:
        cursor.execute(f"SELECT * from video_games_sales")
        result = cursor.fetchall()
        cols = [desc[0] for desc in cursor.description]

    return pd.DataFrame(result, columns=cols) 
      
def Q1(video_games,vgsales):
    fig, ax = plt.subplots()
    top_games = (
        video_games
        .sort_values("Rating", ascending=False)
        .drop_duplicates(subset=["Title"])
        .head(10)
    )
    sns.barplot(
        x="Rating",
        y="Title",
        data=top_games,
        ax=ax
    )
    ax.set_title("Top-Rated Games by User Reviews")
    ax.set_xlabel("Average Rating")
    ax.set_ylabel("Game Title")
    fig.tight_layout()
    return top_games, fig

def Q2(video_games,vgsales):

    fig, ax = plt.subplots()
    dev_avg = (
    video_games
        .groupby("Team_Cleaned", as_index=False)
        .agg(Average_Rating=("Rating", "mean"))
        .sort_values("Average_Rating", ascending=False)
     )
    top_devs = dev_avg.head(10)

    sns.barplot(
        data=top_devs,
        x="Average_Rating",
        y="Team_Cleaned",
        ax=ax
    )
    ax.set_title("Top Developers by Average Rating")
    ax.set_xlabel("Average Rating")
    ax.set_ylabel("Developer Team")
    fig.tight_layout()
    return top_devs, fig


def Q3(video_games,vgsales):

    fig, ax = plt.subplots()
    genre_counts = (
        video_games["Genres"]
        .value_counts()
        .reset_index()
    )
    genre_counts.columns= ["Genre","Count"]
    sns.barplot(data=genre_counts.head(10), x="Count", y="Genre",ax=ax)
    ax.set_title("Most Common Game Genres")
    ax.set_xlabel("Number of Games")
    ax.set_ylabel("Genres")
    fig.tight_layout()
    return genre_counts, fig


def Q4(video_games,vgsales):

    fig, ax = plt.subplots()
    highest_backlog = (
        video_games
        .assign(backlog_diff = video_games['Backlogs_num'] - video_games['Wishlist_num'])
        .sort_values('backlog_diff', ascending=False)
        .head(10)
    )
    sns.barplot(
        data=highest_backlog,
        x='backlog_diff',
        y='Title',
        ax=ax
    )    
    ax.set_title("Games with Highest Backlog vs Wishlist Gap")
    ax.set_xlabel("Backlog - Wishlist")
    ax.set_ylabel("Game Title")
    fig.tight_layout()
    return highest_backlog, fig


def Q5(video_games,vgsales):

    fig, ax = plt.subplots()
    release_year = (pd.to_datetime(video_games["Release_Date"]).dt.year.astype("Int64"))
    gamesTrend = video_games.groupby(release_year).agg(Game_Count=("Title", "count"))
    ax.plot(gamesTrend.index, gamesTrend["Game_Count"])
    ax.set_title("Game Release Trend Over the Years")
    ax.set_xlabel("Release Year")
    ax.set_ylabel("Number of Games")
    fig.tight_layout()
    return gamesTrend, fig


def Q6(video_games,vgsales):

    fig, ax = plt.subplots()
    distribution = video_games['Rating'].value_counts()
    ax.plot(distribution.sort_index())
    ax.set_title("Distribution of User Ratings")
    ax.set_xlabel("Rating")
    ax.set_ylabel("Number of Games")
    fig.tight_layout()
    return distribution, fig

def Q7(video_games,vgsales):
    fig, ax = plt.subplots()
    top_wishlist = (
        video_games
        .sort_values("Wishlist_num", ascending=False)
        .head(10)
    )
    ax.bar(
        top_wishlist["Title"],
        top_wishlist["Wishlist_num"]
    )
    ax.set_title("Top 10 Most Wishlisted Games")
    ax.set_xlabel("Game Title")
    ax.set_ylabel("Wishlist Count ")
    ax.tick_params(axis="x", rotation=90)
    fig.tight_layout()
    return top_wishlist, fig


def Q8(video_games,vgsales):
    fig, ax = plt.subplots()
    avg_plays= video_games.groupby("Genres_Cleaned", as_index=False).agg(Average_plays = ("Plays_num","mean")).sort_values("Average_plays", ascending=False).head(10)
    ax.barh(avg_plays["Genres_Cleaned"], avg_plays["Average_plays"])
    ax.set_title("Average Number of Plays per Genre")
    ax.set_xlabel("Average Plays")
    ax.set_ylabel("Genre")
    # ax.tick_params(axis="x", rotation=90)
    fig.tight_layout()
    return avg_plays, fig

def Q9(video_games,vgsales):
    fig, ax = plt.subplots()
    studio_stats = (
        video_games
        .groupby("Team_Cleaned", as_index=False)
        .agg(
            Total_Games=("Title", "count"),
            Avg_Rating=("Rating", "mean")
        )
        .sort_values(["Total_Games", "Avg_Rating"], ascending=False)
        .head(15)
    )
    ax.bar(
        studio_stats["Team_Cleaned"],
        studio_stats["Total_Games"]
    )
    ax.set_xlabel("Studio")
    ax.set_ylabel("Total Games Produced")
    ax.tick_params(axis="x", rotation=90)

    ax2 = ax.twinx()
    ax2.plot(
        studio_stats["Team_Cleaned"],
        studio_stats["Avg_Rating"]
    )
    ax2.set_ylabel("Average Rating")
    ax2.legend()
    ax.set_title("Studio Productivity vs Impact")
    # ax.tick_params(axis="x", rotation=90)
    # fig.tight_layout()
    return studio_stats, fig

def Q10(video_games,vgsales):
    fig, ax = plt.subplots()
    region_sales = vgsales[["NA_Sales","EU_Sales","JP_Sales","Other_Sales"]].sum()
    ax.bar(region_sales.index,region_sales)
    ax.set_title("Total Game Sales by Region")
    ax.set_xlabel("Region")
    ax.set_ylabel("Sales")
    # ax.tick_params(axis="x", rotation=90)
    # fig.tight_layout()
    return region_sales, fig

def Q11(video_games,vgsales):
    fig, ax = plt.subplots()
    bestSellingPlatform  = (vgsales.groupby("Platform",as_index=False).agg(SalesByPlatform = ("Global_Sales","sum")).sort_values("SalesByPlatform",ascending=False))
    ax.plot(bestSellingPlatform["Platform"],bestSellingPlatform["SalesByPlatform"],marker="o")
    ax.set_title("Top 10 Best-Selling Platforms")
    ax.set_xlabel("Platform")
    ax.set_ylabel("Global Sales (Millions)")
    ax.tick_params(axis="x", rotation=90)
    ax.grid(True)
    # fig.tight_layout()
    return bestSellingPlatform, fig

def Q12(video_games,vgsales):
    fig, ax = plt.subplots()
    salestrendOverYears = vgsales.groupby("Year",as_index=False).agg(
        SalesOverYear = ("Global_Sales","sum")
    )    
    ax.plot(salestrendOverYears["Year"],salestrendOverYears["SalesOverYear"],marker="o")
    ax.set_title("Global Sales Over Time")
    ax.set_xlabel("Year")
    ax.set_ylabel(" Sales ")
    # ax.tick_params(axis="x", rotation=90)
    ax.grid(True)
    # fig.tight_layout()
    return salestrendOverYears, fig

def Q13(video_games,vgsales):
    fig, ax = plt.subplots()
    topPublisherBySales = (vgsales.groupby("Publisher",as_index=False).agg(
        SalesOverYear = ("Global_Sales","sum")).sort_values("SalesOverYear",ascending=False)
    ).head(15) 
    ax.plot(topPublisherBySales["Publisher"],topPublisherBySales["SalesOverYear"],marker="o")
    ax.set_title("Top Publishers by Global Sales")
    ax.set_xlabel("Publisher")
    ax.set_ylabel(" Sales ")
    ax.tick_params(axis="x", rotation=90)
    ax.grid(True)
    # fig.tight_layout()
    return topPublisherBySales, fig

def Q14(video_games,vgsales):
    fig, ax = plt.subplots()
    top_games = vgsales.sort_values("Global_Sales", ascending=False).head(10)
    ax.barh(top_games["Name"], top_games["Global_Sales"])
    ax.set_title("Top 10 Best-Selling Games")
    ax.set_xlabel("Global Sales (Millions)")
    ax.set_ylabel(" Game ")
    # ax.tick_params(axis="x", rotation=90)
    # ax.grid(True)
    # fig.tight_layout()
    return top_games, fig


def Q15(video_games,vgsales):
    RegionalSalesCompare = (
        vgsales
        .groupby("Platform", as_index=False)
        .agg(
            NA_Sales=("NA_Sales", "sum"),
            EU_Sales=("EU_Sales", "sum"),
            JP_Sales=("JP_Sales", "sum"),
            Other_Sales=("Other_Sales", "sum")
        )
        .sort_values(
            ["NA_Sales", "EU_Sales", "JP_Sales", "Other_Sales"],
            ascending=False
        )
        .head(10)
    )
    x = np.arange(len(RegionalSalesCompare))
    width = 0.2
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(x - 1.5*width, RegionalSalesCompare["NA_Sales"], width, label="NA Sales")
    ax.bar(x - 0.5*width, RegionalSalesCompare["EU_Sales"], width, label="EU Sales")
    ax.bar(x + 0.5*width, RegionalSalesCompare["JP_Sales"], width, label="JP Sales")
    ax.bar(x + 1.5*width, RegionalSalesCompare["Other_Sales"], width, label="Other Sales")
    ax.set_xticks(x)
    ax.set_xticklabels(RegionalSalesCompare["Platform"], rotation=45)
    ax.set_title("Regional Sales Comparison for Top 10 Platforms")
    ax.set_xlabel("Platform")
    ax.set_ylabel("Sales (Millions)")
    ax.grid(True, axis="y")
    ax.legend()
    fig.tight_layout()
    return RegionalSalesCompare, fig

def Q16(video_games, vgsales):
    vgsales["Global_Sales"] = pd.to_numeric(
        vgsales["Global_Sales"], errors="coerce"
    )
    vgsales["Year"] = pd.to_numeric(
        vgsales["Year"], errors="coerce"
    )
    marketEvolvedByTime = (vgsales.groupby(["Platform","Year"]).agg(Global_Sales = ("Global_Sales","sum")).sort_values("Global_Sales",ascending=False).reset_index())
    platform_trend = marketEvolvedByTime.pivot(
        index="Year",
        columns="Platform",
        values="Global_Sales"
    ) .fillna(0) 

    print(platform_trend.reset_index())
    fig, ax = plt.subplots(figsize=(14, 8))
    platform_trend.plot(
        kind="area",
        alpha=0.8,
        ax=ax
    )
    ax.set_title("Platform Market Evolution Over Time")
    ax.set_xlabel("Year")
    ax.set_ylabel("Global Sales")
    ax.legend(
        bbox_to_anchor=(1.05, 1),
        loc="upper left"
    )
    return platform_trend.reset_index(), fig

def Q17(video_games,vgsales):
    genre_region = vgsales.groupby("Genre",as_index=False)[["NA_Sales","EU_Sales","JP_Sales","Other_Sales"]].sum()
    x = np.arange(len(genre_region["Genre"]))
    width = 0.2
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(x - 1.5*width, genre_region["NA_Sales"], width, label="NA Sales")
    ax.bar(x - 0.5*width, genre_region["EU_Sales"], width, label="EU Sales")
    ax.bar(x + 0.5*width, genre_region["JP_Sales"], width, label="JP Sales")
    ax.bar(x + 1.5*width, genre_region["Other_Sales"], width, label="Other Sales")
    ax.set_xticks(x)
    ax.set_xticklabels(genre_region["Genre"], rotation=45)
    ax.set_title("Regional Genre Preferences")
    ax.set_xlabel("Genre")
    ax.set_ylabel("Sales (Millions)")
    ax.grid(True, axis="y")
    ax.legend()
    fig.tight_layout()
    return genre_region, fig

def Q18(video_games,vgsales):
    yearly_sales = vgsales.groupby("Year",as_index=False)[["NA_Sales","EU_Sales","JP_Sales","Other_Sales"]].sum()
    x = np.arange(len(yearly_sales["Year"]))
    width = 0.2
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(x - 1.5*width, yearly_sales["NA_Sales"], width, label="NA Sales")
    ax.bar(x - 0.5*width, yearly_sales["EU_Sales"], width, label="EU Sales")
    ax.bar(x + 0.5*width, yearly_sales["JP_Sales"], width, label="JP Sales")
    ax.bar(x + 1.5*width, yearly_sales["Other_Sales"], width, label="Other Sales")
    ax.set_xticks(x)
    ax.set_xticklabels(yearly_sales["Year"], rotation=45)
    ax.set_title("Yearly Sales  by Region")
    ax.set_xlabel("Year")
    ax.set_ylabel("Sales")
    ax.grid(True, axis="y")
    ax.legend()
    fig.tight_layout()
    return yearly_sales, fig

def Q19(video_games,vgsales):
    fig, ax = plt.subplots()
    avg_publisher_sales = (
        vgsales.groupby("Publisher")["Global_Sales"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )
    ax.barh(avg_publisher_sales.index,avg_publisher_sales.values)
    ax.set_title("Average Sales per Publisher (Top 10)")
    ax.set_xlabel("Avg Sales (Millions)")
    ax.set_ylabel(" Publisher ")
    # ax.tick_params(axis="x", rotation=90)
    # ax.grid(True)
    # fig.tight_layout()
    return avg_publisher_sales, fig


def Q21(video_games,vgsales):
    fig, ax = plt.subplots()
    genre_global_sales = vgsales.groupby("Genre",as_index=False)[["Global_Sales"]].sum()

    ax.plot(genre_global_sales["Genre"],genre_global_sales["Global_Sales"],marker="o")
    ax.set_title("Top Publishers by Global Sales")
    ax.set_xlabel("Genre")
    ax.set_ylabel(" Sales (Millions) ")
    ax.tick_params(axis="x", rotation=90)
    # ax.grid(True)
    # fig.tight_layout()
    return genre_global_sales, fig

def Q22(video_games,vgsales):
    fig, ax = plt.subplots()
    games = video_games.rename(columns={
        "Title": "Name",
    })
    rating_sales = (
        games.merge(vgsales, on="Name")
        .groupby("Rating")["Global_Sales"]
        .mean()
    )
    ax.plot(rating_sales.index, rating_sales.values, marker="o")
    ax.set_title("Average Global Sales vs User Rating")
    ax.set_xlabel("Rating")
    ax.set_ylabel("Avg Global Sales")
    # ax.tick_params(axis="x", rotation=90)
    # ax.grid(True)
    # fig.tight_layout()
    return rating_sales, fig

def Q23(video_games,vgsales):
    fig, ax = plt.subplots()
    games = video_games.rename(columns={
     "Title": "Name",
    })
    high_rated = games[games["Rating"] > 4]

    platform_high  = (
        high_rated.merge(vgsales, on="Name")
        .groupby("Platform")["Name"]
        .count()
        .sort_values(ascending=False)
    )
    ax.barh(platform_high.index, platform_high.values)
    ax.set_title("Platforms with Most High-Rated Games (Rating > 4)")
    ax.set_xlabel("Number of High-Rated Games")
    ax.set_ylabel("Platform")
    return platform_high, fig

def Q24(video_games,vgsales):
    fig, ax = plt.subplots()
    yearly_sales = vgsales.groupby("Year")["Global_Sales"].sum()
    ax.plot(yearly_sales.index, yearly_sales.values)
    ax.set_title("Global Sales Trend Over Time")
    ax.set_xlabel("Year")
    ax.set_ylabel("Global Sales")
    return yearly_sales, fig

def Q25(video_games,vgsales):
    fig, ax = plt.subplots()
    games = video_games.rename(columns={
     "Title": "Name",
    })
    merged = games.merge(vgsales, on="Name")
    ax.scatter(merged["Wishlist_num"], merged["Global_Sales"])
    ax.set_title("Wishlist vs Global Sales")
    ax.set_xlabel("Wishlist Count")
    ax.set_ylabel("Global Sales")
    return merged, fig

def Q26(video_games,vgsales):
    fig, ax = plt.subplots()
    games = video_games.rename(columns={
     "Title": "Name",
    })
    merged = games.merge(vgsales, on="Name")
    genre_engagement = (
    merged.groupby("Genre")[["Wishlist_num", "Global_Sales"]]
    .mean()
    )
    ax.barh(genre_engagement.index,genre_engagement["Global_Sales"])
    ax.set_title("Highest engagement but lowest sales")
    ax.set_xlabel("Sales")
    ax.set_ylabel("Genre")
    return genre_engagement, fig

def Q27(video_games,vgsales):
    fig, ax = plt.subplots()
    games = video_games.rename(columns={
     "Title": "Name",
    })
    ax.scatter(games["Wishlist_num"], games["Rating"])
    ax.set_title("Wishlist vs Rating")
    ax.set_xlabel("Wishlist Count")
    ax.set_ylabel("Rating")
    return games, fig

def Q28(video_games,vgsales):
    fig, ax = plt.subplots()
    games = video_games.rename(columns={
     "Title": "Name",
    })
    merged = games.merge(vgsales, on="Name")
    engagement_by_genre = (
        merged.groupby("Genre")["Wishlist_num"]
        .mean()
        .sort_values(ascending=False)
    )
    ax.barh(engagement_by_genre.index,engagement_by_genre.values)
    ax.set_title("User Engagement by Genre")
    ax.set_xlabel("Genre")
    ax.set_ylabel("Avg Wishlist")
    return engagement_by_genre, fig

def Q29(video_games,vgsales):
    fig, ax = plt.subplots()

    top_combos = (
        vgsales.groupby(["Genre", "Platform"])["Global_Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )
    top_combos_df = top_combos.reset_index()
    ax.barh(top_combos_df["Genre"] + " | " + top_combos_df["Platform"],top_combos_df["Global_Sales"])
    ax.set_title("Top 10 Genre + Platform Combinations by Global Sales")
    ax.set_xlabel("Sales")
    ax.set_ylabel("Genre | Platform")
    return top_combos_df, fig

def Q30(video_games,vgsales):
    fig, ax = plt.subplots(figsize=(10, 6))
    regional_sales = (
        vgsales[["Genre", "NA_Sales", "EU_Sales", "JP_Sales", "Other_Sales"]]
        .assign(
            NA_Sales = lambda x: pd.to_numeric(x["NA_Sales"], errors="coerce"),
            EU_Sales = lambda x: pd.to_numeric(x["EU_Sales"], errors="coerce"),
            JP_Sales = lambda x: pd.to_numeric(x["JP_Sales"], errors="coerce"),
            Other_Sales = lambda x: pd.to_numeric(x["Other_Sales"], errors="coerce")
        )
        .groupby("Genre")[["NA_Sales", "EU_Sales", "JP_Sales", "Other_Sales"]]
        .sum()
    )

    sns.heatmap(
        regional_sales,
        annot=True,
        fmt=".1f",
        linewidths=0.5,
        ax=ax
    )
    ax.set_title("Regional Sales Heatmap by Genre")
    ax.set_xlabel("Region")
    ax.set_ylabel("Genre")
    return regional_sales, fig