#!/bin/bash

git add .
git commit -m $1
git push bb main
read -p ""
clear
