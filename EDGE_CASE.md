# Document your edge case here
- To get marks for this section you will need to explain to your tutor:
1) The edge case you identified
2) How you have accounted for this in your implementation


An edge case is the data returned from the /stats route if no students are present. The minimum, maximum and average of an empty sequence are undefined. I chose to just put 0 as a placeholder value for the minimum, maximum and average if no students are present.