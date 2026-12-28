import googleapiclient.discovery
from authenticate import load_credentials


def main():
    youtube = googleapiclient.discovery.build(
        "youtube", "v3", credentials=load_credentials()
    )

    # test fetch a video
    # api docs - https://developers.google.com/youtube/data
    print(youtube.videos().list(
        part="snippet,contentDetails,statistics",
        id="5ClCaPmAA7s"
    ).execute())


if __name__ == "__main__":
    main()
