'''
Program name: Quality Assurance Scripting
Programmer: Alfredo Catzin
Date: 2025-10-20
Version: 2.0
Description: Create a script that a user is able to parse and input data from a QA CSV into a database
Argparse/MongoDB/Load DB/Duplicates
'''

import pymongo
import pandas as pd
import argparse
import csv
from pathlib import Path
from datetime import datetime, timedelta, time

myClient = pymongo.MongoClient("mongodb://localhost:27017/")
catzDB = myClient["reckoning"]

parser = argparse.ArgumentParser(description='A user is able to parse/input data from a QA xlsx into a DB')
parser.add_argument('--fill', metavar= "FILE", type= Path, nargs='+', default= (), help='excel files to be processed into collections')
parser.add_argument('--user', type= str, help='returns all entries of a particular user from both collections')
parser.add_argument('--repeatable', type= str, help='returns all repeatable bugs from both collections')
parser.add_argument('--blocker', type= str, help='returns all blocker bugs from both collections')
parser.add_argument('--repeat_blocker', metavar=('REPEATABLE', 'BLOCKER'), nargs=2, help='returns all repeatable AND blocker bugs from both collections')
parser.add_argument('--date', type= str, help='returns all reports from a particular date from both collections')
parser.add_argument('--verbose', action='store_true', dest='long_verbose', help='all records matching parameters specified from both collections')
parser.add_argument('--v', action='store_true', dest='short_verbose', help='count of records matching parameters specified from both collections')
args = parser.parse_args()

userCSV = 'kevDawg.csv'
repeatableCSV = 'repeatableBugs.csv'
blockerCSV = 'blockerBugs.csv'
rnbCSV = 'rnbBugs.csv'
dateCSV = 'bugsReportedOnDate.csv'

#fill
if args.fill:
    excel_files: list[pd.DataFrame] = []
    for path in args.fill:
        dfFill = pd.read_excel(path)
        excel_files.append(dfFill)
        records = dfFill.to_dict('records')
        mycol = catzDB[path.stem] #name collection after their respecting file path name (excluding ext)
        # mycol.insert_many(records)
        # print(dfFill)
        if args.long_verbose:
            print(f'{path}: \n{dfFill}')
        if args.short_verbose:
            print(f'{path} \n{len(records)} records')

#user
if args.user:
    query = {'Test Owner': {'$regex': f'^{args.user}$', '$options': 'i'}} # case insensitive query for a particular user
    user: list[pd.DataFrame] = []
    for col in catzDB.list_collection_names():
        records = list(catzDB[col].find(query, {'_id': 0}))
        # print(records)
        dfUser = pd.DataFrame(records)
        user.append(dfUser)
    if user:
        concatCol = pd.concat(user)
        concatCol = concatCol.drop_duplicates(subset=['Category', 'Test Case'], keep='first')
        # print(concatCol)
        concatCol.to_csv(userCSV, index=False)
    if args.long_verbose:
        print(concatCol)
    if args.short_verbose:
        print(f'{len(concatCol)} records found for user {args.user}')

# repeatable
if args.repeatable:
    query = {'Repeatable?': {'$regex': f'^{args.repeatable}$', '$options': 'i'}} # case insensitive query for repeatable bugs
    repeat: list[pd.DataFrame] = []
    for col in catzDB.list_collection_names():
        records = list(catzDB[col].find(query, {'_id': 0}))
        # print(records)
        dfRepeatable = pd.DataFrame(records)
        repeat.append(dfRepeatable)
    if repeat: 
        concatCol = pd.concat(repeat)
        concatCol = concatCol.drop_duplicates(subset=['Category', 'Test Case'], keep='first')
        # print(concatCol)
        concatCol.to_csv(repeatableCSV, index=False)
    if args.long_verbose:
        print(concatCol)
    if args.short_verbose:
        print(f'{len(concatCol)} records found for repeatable bugs')

# blocker
if args.blocker:
    query = {'Blocker?': {'$regex': f'^{args.blocker}$', '$options': 'i'}} # case insensitive query for blocker bugs
    blocker: list[pd.DataFrame] = []
    for col in catzDB.list_collection_names():
        records = list(catzDB[col].find(query, {'_id': 0}))
        #print(records)
        dfBlocker = pd.DataFrame(records)
        blocker.append(dfBlocker)
    if blocker:
        concatCol = pd.concat(blocker)
        concatCol = concatCol.drop_duplicates(subset=['Category', 'Test Case'], keep='first')
        # print(concatCol)
        concatCol.to_csv(blockerCSV, index=False)
    if args.long_verbose:
        print(concatCol)
    if args.short_verbose:
        print(f'{len(concatCol)} records found for blocker bugs')

#repeatable AND blocker
if args.repeat_blocker:
    repeatable, blocker = args.repeat_blocker
    query = {
        'Repeatable?': {'$regex': f'^{repeatable}$', '$options': 'i'},
        'Blocker?': {'$regex': f'^{blocker}$', '$options': 'i'}
    } # case insensitive logical AND query to find repeatable AND blocker bugs

    rnb: list[pd.DataFrame] = []
    for col in catzDB.list_collection_names():
        records = list(catzDB[col].find(query, {'_id': 0}))
        dfRnB = pd.DataFrame(records)
        rnb.append(dfRnB)
    if rnb:
        concatCol = pd.concat(rnb)
        concatCol = concatCol.drop_duplicates(subset=['Category', 'Test Case'], keep='first')
        # print(concatCol)
        concatCol.to_csv(rnbCSV, index=False)
    if args.long_verbose:
        print(concatCol)
    if args.short_verbose:
        print(f'{len(concatCol)} records found for repeatable AND blocker bugs')

#date
if args.date:
    queryDate = pd.to_datetime(args.date).date()
    startDate = datetime.combine(queryDate, time.min)
    nextDay = startDate + timedelta(days=1)
    query = {'Build #': {'$gte': startDate, '$lt': nextDay}} #custom query to find all entires from a particular date (i was only able to get it to work using two different dates which was weird)

    date: list[pd.DataFrame] = []
    for col in catzDB.list_collection_names():
        records = list(catzDB[col].find(query, {'_id': 0}))
        if not records:
            continue
        dfDate = pd.DataFrame(records)
        date.append(dfDate)
    if date:
        concatCol = pd.concat(date)
        concatCol = concatCol.drop_duplicates(subset=['Category', 'Test Case'], keep='first')
        concatCol.to_csv(dateCSV, index=False)
    if args.long_verbose:
        print(concatCol)
    if args.short_verbose:
        print(f'{len(concatCol)} records found for bugs reported on {args.date}')