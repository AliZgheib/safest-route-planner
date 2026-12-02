export type Member = {
  name: string;
  initials: string;
  // What this person works on. Add it once the team has agreed who does what.
  focus?: string[];
};

// In alphabetical order by first name.
export const team: Member[] = [
  { name: "Ali Zgheib", initials: "AZ" },
  { name: "Clara Verani", initials: "CV" },
  { name: "Faria Islam", initials: "FI" },
  { name: "Kap Thang", initials: "KT" },
  { name: "Priyanka Kumari", initials: "PK" },
];
