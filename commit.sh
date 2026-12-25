#!/bin/bash

git add .
git commit -m $1
git push m main
read -p ""
clear
