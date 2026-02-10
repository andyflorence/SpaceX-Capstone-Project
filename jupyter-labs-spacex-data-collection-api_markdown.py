"""
SpaceX Falcon 9 First Stage Landing Prediction
======================================================================
Lab 1: Collecting the Data via API

Original: Jupyter Notebook
Converted to: Python Script with Markdown Comments
Date: 2026-02-10
"""


#===============================================================================
# MARKDOWN CELL 1
#===============================================================================
# <p style="text-align:center">
#     <a href="https://skills.network" target="_blank">
#     <img src="https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/assets/logos/SN_web_lightmode.png" width="200" alt="Skills Network Logo">
#     </a>
# </p>

#===============================================================================
# MARKDOWN CELL 2
#===============================================================================
# # **SpaceX  Falcon 9 first stage Landing Prediction**

#===============================================================================
# MARKDOWN CELL 3
#===============================================================================
# # Lab 1: Collecting the data

#===============================================================================
# MARKDOWN CELL 4
#===============================================================================
# Estimated time needed: **45** minutes

#===============================================================================
# MARKDOWN CELL 5
#===============================================================================
# In this capstone, we will predict if the Falcon 9 first stage will land successfully. SpaceX advertises Falcon 9 rocket launches on its website with a cost of 62 million dollars; other providers cost upward of 165 million dollars each, much of the savings is because SpaceX can reuse the first stage. Therefore if we can determine if the first stage will land, we can determine the cost of a launch. This information can be used if an alternate company wants to bid against SpaceX for a rocket launch. In this lab, you will collect and make sure the data is in the correct format from an API. The following is an example of a successful and launch.

#===============================================================================
# MARKDOWN CELL 6
#===============================================================================
# ![](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DS0701EN-SkillsNetwork/lab_v2/images/landing_1.gif)

#===============================================================================
# MARKDOWN CELL 7
#===============================================================================
# Several examples of an unsuccessful landing are shown here:

#===============================================================================
# MARKDOWN CELL 8
#===============================================================================
# ![](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DS0701EN-SkillsNetwork/lab_v2/images/crash.gif)

#===============================================================================
# MARKDOWN CELL 9
#===============================================================================
# Most unsuccessful landings are planned. Space X performs a controlled landing in the oceans.

#===============================================================================
# MARKDOWN CELL 10
#===============================================================================
# ## Objectives

#===============================================================================
# MARKDOWN CELL 11
#===============================================================================
# In this lab, you will make a get request to the SpaceX API. You will also do some basic data wrangling and formating. 
#
# - Request to the SpaceX API
# - Clean the requested data

#===============================================================================
# MARKDOWN CELL 12
#===============================================================================
# ----

#===============================================================================
# MARKDOWN CELL 13
#===============================================================================
# ## Import Libraries and Define Auxiliary Functions

#===============================================================================
# MARKDOWN CELL 14
#===============================================================================
# We will import the following libraries into the lab

#-------------------------------------------------------------------------------
# CODE CELL 1
#-------------------------------------------------------------------------------

# Requests allows us to make HTTP requests which we will use to get data from an API
import requests
# Pandas is a software library written for the Python programming language for data manipulation and analysis.
import pandas as pd
# NumPy is a library for the Python programming language, adding support for large, multi-dimensional arrays and matrices, along with a large collection of high-level mathematical functions to operate on these arrays
import numpy as np
# Datetime is a library that allows us to represent dates
import datetime

# Setting this option will print all collumns of a dataframe
pd.set_option('display.max_columns', None)
# Setting this option will print all of the data in a feature
pd.set_option('display.max_colwidth', None)

#===============================================================================
# MARKDOWN CELL 15
#===============================================================================
# Below we will define a series of helper functions that will help us use the API to extract information using identification numbers in the launch data.
#
# From the <code>rocket</code> column we would like to learn the booster name.

#-------------------------------------------------------------------------------
# CODE CELL 2
#-------------------------------------------------------------------------------

# Takes the dataset and uses the rocket column to call the API and append the data to the list
def getBoosterVersion(data):
    for x in data['rocket']:
       if x:
        response = requests.get("https://api.spacexdata.com/v4/rockets/"+str(x)).json()
        BoosterVersion.append(response['name'])

#===============================================================================
# MARKDOWN CELL 16
#===============================================================================
# From the <code>launchpad</code> we would like to know the name of the launch site being used, the logitude, and the latitude.

#-------------------------------------------------------------------------------
# CODE CELL 3
#-------------------------------------------------------------------------------

# Takes the dataset and uses the launchpad column to call the API and append the data to the list
def getLaunchSite(data):
    for x in data['launchpad']:
       if x:
         response = requests.get("https://api.spacexdata.com/v4/launchpads/"+str(x)).json()
         Longitude.append(response['longitude'])
         Latitude.append(response['latitude'])
         LaunchSite.append(response['name'])

#===============================================================================
# MARKDOWN CELL 17
#===============================================================================
# From the <code>payload</code> we would like to learn the mass of the payload and the orbit that it is going to.

#-------------------------------------------------------------------------------
# CODE CELL 4
#-------------------------------------------------------------------------------

# Takes the dataset and uses the payloads column to call the API and append the data to the lists
def getPayloadData(data):
    for load in data['payloads']:
       if load:
        response = requests.get("https://api.spacexdata.com/v4/payloads/"+load).json()
        PayloadMass.append(response['mass_kg'])
        Orbit.append(response['orbit'])

#===============================================================================
# MARKDOWN CELL 18
#===============================================================================
# From <code>cores</code> we would like to learn the outcome of the landing, the type of the landing, number of flights with that core, whether gridfins were used, wheter the core is reused, wheter legs were used, the landing pad used, the block of the core which is a number used to seperate version of cores, the number of times this specific core has been reused, and the serial of the core.

#-------------------------------------------------------------------------------
# CODE CELL 5
#-------------------------------------------------------------------------------

# Takes the dataset and uses the cores column to call the API and append the data to the lists
def getCoreData(data):
    for core in data['cores']:
            if core['core'] != None:
                response = requests.get("https://api.spacexdata.com/v4/cores/"+core['core']).json()
                Block.append(response['block'])
                ReusedCount.append(response['reuse_count'])
                Serial.append(response['serial'])
            else:
                Block.append(None)
                ReusedCount.append(None)
                Serial.append(None)
            Outcome.append(str(core['landing_success'])+' '+str(core['landing_type']))
            Flights.append(core['flight'])
            GridFins.append(core['gridfins'])
            Reused.append(core['reused'])
            Legs.append(core['legs'])
            LandingPad.append(core['landpad'])

#===============================================================================
# MARKDOWN CELL 19
#===============================================================================
# Now let's start requesting rocket launch data from SpaceX API with the following URL:

#-------------------------------------------------------------------------------
# CODE CELL 6
#-------------------------------------------------------------------------------

spacex_url="https://api.spacexdata.com/v4/launches/past"

#-------------------------------------------------------------------------------
# CODE CELL 7
#-------------------------------------------------------------------------------

response = requests.get(spacex_url)

#===============================================================================
# MARKDOWN CELL 20
#===============================================================================
# Check the content of the response

#-------------------------------------------------------------------------------
# CODE CELL 8
#-------------------------------------------------------------------------------

#print(response.content)
print(len(response.content))

#===============================================================================
# MARKDOWN CELL 21
#===============================================================================
# You should see the response contains massive information about SpaceX launches. Next, let's try to discover some more relevant information for this project.

#===============================================================================
# MARKDOWN CELL 22
#===============================================================================
# ### Task 1: Request and parse the SpaceX launch data using the GET request

#===============================================================================
# MARKDOWN CELL 23
#===============================================================================
# To make the requested JSON results more consistent, we will use the following static response object for this project:

#-------------------------------------------------------------------------------
# CODE CELL 9
#-------------------------------------------------------------------------------

static_json_url='https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/API_call_spacex_api.json'

#===============================================================================
# MARKDOWN CELL 24
#===============================================================================
# We should see that the request was successfull with the 200 status response code

#-------------------------------------------------------------------------------
# CODE CELL 10
#-------------------------------------------------------------------------------

response=requests.get(static_json_url)

#-------------------------------------------------------------------------------
# CODE CELL 11
#-------------------------------------------------------------------------------

response.status_code
print(len(response.content))

#===============================================================================
# MARKDOWN CELL 25
#===============================================================================
# Now we decode the response content as a Json using <code>.json()</code> and turn it into a Pandas dataframe using <code>.json_normalize()</code>

#-------------------------------------------------------------------------------
# CODE CELL 12
#-------------------------------------------------------------------------------

# Use json_normalize meethod to convert the json result into a dataframe
data = response.json()
data = pd.json_normalize(data)

#===============================================================================
# MARKDOWN CELL 26
#===============================================================================
# Using the dataframe <code>data</code> print the first 5 rows

#-------------------------------------------------------------------------------
# CODE CELL 13
#-------------------------------------------------------------------------------

# Get the head of the dataframe
data.head()
#df_launch.shape

#===============================================================================
# MARKDOWN CELL 27
#===============================================================================
# You will notice that a lot of the data are IDs. For example the rocket column has no information about the rocket just an identification number.
#
# We will now use the API again to get information about the launches using the IDs given for each launch. Specifically we will be using columns <code>rocket</code>, <code>payloads</code>, <code>launchpad</code>, and <code>cores</code>.

#-------------------------------------------------------------------------------
# CODE CELL 14
#-------------------------------------------------------------------------------

# Lets take a subset of our dataframe keeping only the features we want and the flight number, and date_utc.
data = data[['rocket', 'payloads', 'launchpad', 'cores', 'flight_number', 'date_utc']]

# We will remove rows with multiple cores because those are falcon rockets with 2 extra rocket boosters and rows that have multiple payloads in a single rocket.
data = data[data['cores'].map(len)==1]
data = data[data['payloads'].map(len)==1]

# Since payloads and cores are lists of size 1 we will also extract the single value in the list and replace the feature.
data['cores'] = data['cores'].map(lambda x : x[0])
data['payloads'] = data['payloads'].map(lambda x : x[0])

# We also want to convert the date_utc to a datetime datatype and then extracting the date leaving the time
data['date'] = pd.to_datetime(data['date_utc']).dt.date

# Using the date we will restrict the dates of the launches
data = data[data['date'] <= datetime.date(2020, 11, 13)]

#===============================================================================
# MARKDOWN CELL 28
#===============================================================================
# * From the <code>rocket</code> we would like to learn the booster name
#
# * From the <code>payload</code> we would like to learn the mass of the payload and the orbit that it is going to
#
# * From the <code>launchpad</code> we would like to know the name of the launch site being used, the longitude, and the latitude.
#
# * **From <code>cores</code> we would like to learn the outcome of the landing, the type of the landing, number of flights with that core, whether gridfins were used, whether the core is reused, whether legs were used, the landing pad used, the block of the core which is a number used to seperate version of cores, the number of times this specific core has been reused, and the serial of the core.**
#
# The data from these requests will be stored in lists and will be used to create a new dataframe.

#-------------------------------------------------------------------------------
# CODE CELL 15
#-------------------------------------------------------------------------------

#Global variables 
BoosterVersion = []
PayloadMass = []
Orbit = []
LaunchSite = []
Outcome = []
Flights = []
GridFins = []
Reused = []
Legs = []
LandingPad = []
Block = []
ReusedCount = []
Serial = []
Longitude = []
Latitude = []

#===============================================================================
# MARKDOWN CELL 29
#===============================================================================
# These functions will apply the outputs globally to the above variables. Let's take a looks at <code>BoosterVersion</code> variable. Before we apply  <code>getBoosterVersion</code> the list is empty:

#-------------------------------------------------------------------------------
# CODE CELL 16
#-------------------------------------------------------------------------------

BoosterVersion

#===============================================================================
# MARKDOWN CELL 30
#===============================================================================
# Now, let's apply <code> getBoosterVersion</code> function method to get the booster version

#-------------------------------------------------------------------------------
# CODE CELL 17
#-------------------------------------------------------------------------------

# Call getBoosterVersion
getBoosterVersion(data)

#===============================================================================
# MARKDOWN CELL 31
#===============================================================================
# the list has now been update

#-------------------------------------------------------------------------------
# CODE CELL 18
#-------------------------------------------------------------------------------

BoosterVersion[0:5]

#===============================================================================
# MARKDOWN CELL 32
#===============================================================================
# we can apply the rest of the  functions here:

#-------------------------------------------------------------------------------
# CODE CELL 19
#-------------------------------------------------------------------------------

# Call getLaunchSite
getLaunchSite(data)

#-------------------------------------------------------------------------------
# CODE CELL 20
#-------------------------------------------------------------------------------

# Call getPayloadData
getPayloadData(data)

#-------------------------------------------------------------------------------
# CODE CELL 21
#-------------------------------------------------------------------------------

# Call getCoreData
getCoreData(data)

#===============================================================================
# MARKDOWN CELL 33
#===============================================================================
# Finally lets construct our dataset using the data we have obtained. We we combine the columns into a dictionary.

#-------------------------------------------------------------------------------
# CODE CELL 22
#-------------------------------------------------------------------------------

launch_dict = {'FlightNumber': list(data['flight_number']),
'Date': list(data['date']),
'BoosterVersion':BoosterVersion,
'PayloadMass':PayloadMass,
'Orbit':Orbit,
'LaunchSite':LaunchSite,
'Outcome':Outcome,
'Flights':Flights,
'GridFins':GridFins,
'Reused':Reused,
'Legs':Legs,
'LandingPad':LandingPad,
'Block':Block,
'ReusedCount':ReusedCount,
'Serial':Serial,
'Longitude': Longitude,
'Latitude': Latitude}

#===============================================================================
# MARKDOWN CELL 34
#===============================================================================
# Then, we need to create a Pandas data frame from the dictionary launch_dict.

#-------------------------------------------------------------------------------
# CODE CELL 23
#-------------------------------------------------------------------------------

# Create a data from launch_dict
data = pd.DataFrame(launch_dict)

#===============================================================================
# MARKDOWN CELL 35
#===============================================================================
# Show the summary of the dataframe

#-------------------------------------------------------------------------------
# CODE CELL 24
#-------------------------------------------------------------------------------

# Show the head of the dataframe
data.head()

#===============================================================================
# MARKDOWN CELL 36
#===============================================================================
# ### Task 2: Filter the dataframe to only include `Falcon 9` launches

#===============================================================================
# MARKDOWN CELL 37
#===============================================================================
# Finally we will remove the Falcon 1 launches keeping only the Falcon 9 launches. Filter the data dataframe using the <code>BoosterVersion</code> column to only keep the Falcon 9 launches. Save the filtered data to a new dataframe called <code>data_falcon9</code>.

#-------------------------------------------------------------------------------
# CODE CELL 25
#-------------------------------------------------------------------------------

# Hint data['BoosterVersion']!='Falcon 1'
data_falcon9 = data[
    data["BoosterVersion"].str.contains("Falcon 9", na=False)
]

#===============================================================================
# MARKDOWN CELL 38
#===============================================================================
# Now that we have removed some values we should reset the FlgihtNumber column

#-------------------------------------------------------------------------------
# CODE CELL 26
#-------------------------------------------------------------------------------

data_falcon9.loc[:,'FlightNumber'] = list(range(1, data_falcon9.shape[0]+1))
data_falcon9

#===============================================================================
# MARKDOWN CELL 39
#===============================================================================
# ## Data Wrangling

#===============================================================================
# MARKDOWN CELL 40
#===============================================================================
# We can see below that some of the rows are missing values in our dataset.

#-------------------------------------------------------------------------------
# CODE CELL 27
#-------------------------------------------------------------------------------

data_falcon9.isnull().sum()

#===============================================================================
# MARKDOWN CELL 41
#===============================================================================
# Before we can continue we must deal with these missing values. The <code>LandingPad</code> column will retain None values to represent when landing pads were not used.

#===============================================================================
# MARKDOWN CELL 42
#===============================================================================
# ### Task 3: Dealing with Missing Values

#===============================================================================
# MARKDOWN CELL 43
#===============================================================================
# Calculate below the mean for the <code>PayloadMass</code> using the <code>.mean()</code>. Then use the mean and the <code>.replace()</code> function to replace `np.nan` values in the data with the mean you calculated.

#-------------------------------------------------------------------------------
# CODE CELL 28
#-------------------------------------------------------------------------------

# Calculate the mean value of PayloadMass column
x = data_falcon9["PayloadMass"].mean()
x
# Replace the np.nan values with its mean value
data_falcon9["PayloadMass"] = data_falcon9["PayloadMass"].fillna(x)

data_falcon9.isnull().sum()

#===============================================================================
# MARKDOWN CELL 44
#===============================================================================
# You should see the number of missing values of the <code>PayLoadMass</code> change to zero.

#-------------------------------------------------------------------------------
# CODE CELL 29
#-------------------------------------------------------------------------------

data_falcon9.to_csv("data_falcon9.csv", index=False)

#===============================================================================
# MARKDOWN CELL 45
#===============================================================================
# Now we should have no missing values in our dataset except for in <code>LandingPad</code>.

#===============================================================================
# MARKDOWN CELL 46
#===============================================================================
# We can now export it to a <b>CSV</b> for the next section,but to make the answers consistent, in the next lab we will provide data in a pre-selected date range.

#===============================================================================
# MARKDOWN CELL 47
#===============================================================================
# <code>data_falcon9.to_csv('dataset_part_1.csv', index=False)</code>

#-------------------------------------------------------------------------------
# CODE CELL 30
#-------------------------------------------------------------------------------

data_falcon9.to_csv('dataset_part_1.csv', index=False)

#===============================================================================
# MARKDOWN CELL 48
#===============================================================================
# ## Authors

#===============================================================================
# MARKDOWN CELL 49
#===============================================================================
# <a href="https://www.linkedin.com/in/joseph-s-50398b136/">Joseph Santarcangelo</a> has a PhD in Electrical Engineering, his research focused on using machine learning, signal processing, and computer vision to determine how videos impact human cognition. Joseph has been working for IBM since he completed his PhD.

#===============================================================================
# MARKDOWN CELL 50
#===============================================================================
# <!--## Change Log
# -->

#===============================================================================
# MARKDOWN CELL 51
#===============================================================================
# <!--
#
# |Date (YYYY-MM-DD)|Version|Changed By|Change Description|
# |-|-|-|-|
# |2020-09-20|1.1|Joseph|get result each time you run|
# |2020-09-20|1.1|Azim |Created Part 1 Lab using SpaceX API|
# |2020-09-20|1.0|Joseph |Modified Multiple Areas|
# -->

#===============================================================================
# MARKDOWN CELL 52
#===============================================================================
# Copyright ©IBM Corporation. All rights reserved.