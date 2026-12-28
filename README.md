
# Guide Buddy

Building AI course project

![Guide Buddy: a blind man walking with a talking phone](/Guide-Buddy-image.png)

## Summary
Guide Buddy is a phone app idea that helps blind and low-vision people walk outside and use buses and trains. It uses the phone camera and AI to see the way, and it guides the person with voice and vibration.

## Background
Walking in the street and using public transport is hard and risky without sight. It is difficult to find the right bus or train, the door, and a free seat.
* Finding the right bus or train
* Finding the door and a free seat
* Crossing streets and avoiding obstacles

This problem affects many blind people in every city, every day. Good guidance gives them more independence and safety.
My motivation: I think technology should help people who find daily travel hard, and blind people need it most.

## How is it used?
The app is used by blind and low-vision people, on the street and at bus stops and stations. The person speaks to the app and hears the answers by voice, with vibration alerts for danger.
Other people are affected too: bus drivers, station staff, people nearby and family members.
The idea should be designed together with blind users, so it solves their real needs.

## Data sources and AI methods
* Machine vision (convolutional neural networks) to detect obstacles, steps, crossings, bus numbers and train doors from the camera.
* Speech recognition and speech output, so the person talks to the app and hears answers.
* Map and public transport timetable data for routes and arrival times.
* Training data: photos of streets, bus stops, buses and train platforms in different weather and light. Good, varied data is the most important part.

## Challenges
* The app does not replace a white cane or a guide dog. It is an extra help, not the only safety tool.
* Mistakes can be dangerous, so it must be tested very carefully.
* Weak internet, crowds, noise and bad light can lower accuracy.
* Privacy: the camera records people in public places.

## What next?
* Guidance inside stations and malls.
* More languages.
* Live connection to bus and train systems.
* Support for smart glasses.
* I would need help from blind users, app developers and AI engineers.

## Demo
A small Python demo (demo.py) shows the voice message idea. It is not real AI. It only shows what the app would say.

## Acknowledgments
* Inspired by the Building AI course by Reaktor and the University of Helsinki.
* Project image created with an AI image tool.
  
