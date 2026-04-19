import ROOT

# Create a histogram with 10 bins from 0 to 10
h = ROOT.TH1F("h", "Histogram", 10, 0, 10)

# Fill the histogram with values
for i in range(10):
    h.Fill(i)

# Print number of entries
print("Entries =", h.GetEntries())

