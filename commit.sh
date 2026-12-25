#!/bin/bash
echo -n "Input commit name:"
read COMMIT_NAME
git add .
git commit -m "$COMMIT_NAME"
git push m main
clear
