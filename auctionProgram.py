import os

auctionData         = {}    # data in dictionary
prevBid             = 0
bidding             = True
auctionWinnerName   = "No winner yet"
auctionWinnerBid    = 0

print('################## Auction Program ##################')
while bidding:
    bidderName = str(input("Enter Bidder Name: "))
    bidValue = int(input("Enter Your Bid: "))
    os.system("cls")
    auctionData[bidderName] = bidValue
    if bidValue > prevBid:
        prevBid           = bidValue
        auctionWinnerName = bidderName
      
    auctionWinnerBid = prevBid  
    moreBid = input("Do you want to enter another bid? type yes or no: ").lower()
    if(moreBid == 'no'):
        bidding = False   
os.system('cls')
print('The winner of the auction is '+auctionWinnerName.upper()+' with the highest bid valued '+str(auctionWinnerBid))
print('All Bids: ')
print(auctionData)