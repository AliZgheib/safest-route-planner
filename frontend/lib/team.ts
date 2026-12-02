export type Member = {
  name: string;
  initials: string;
  // What this person works on. Same as the Proposed Workload Distribution slide.
  focus?: string[];
};

// In alphabetical order by first name.
export const team: Member[] = [
  {
    name: "Ali Zgheib",
    initials: "AZ",
    focus: ["Project setup", "Street data", "Report: Introduction"],
  },
  {
    name: "Clara Verani",
    initials: "CV",
    focus: ["Dijkstra", "Report: Problem Formulation"],
  },
  {
    name: "Faria Islam",
    initials: "FI",
    focus: ["A*", "Report: Methodology"],
  },
  {
    name: "Kap Thang",
    initials: "KT",
    focus: ["Risk data", "Overleaf setup", "Report: Background and Related Work"],
  },
  {
    name: "Priyanka Kumari",
    initials: "PK",
    focus: ["Frontend map display", "Experiments", "Report: Design and Results"],
  },
];
