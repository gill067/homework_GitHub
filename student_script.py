import ROOT

# Create a histogram with 20 bins from 0 to 10
h = ROOT.TH1F("h", "Histogram", 20, 0, 10)

# Fill the histogram with values
for i in range(50):
    h.Fill(i)

# Print number of entries
print("Entries =", h.GetEntries())

