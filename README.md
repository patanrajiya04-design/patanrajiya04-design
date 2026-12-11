<div align="center">

<img src="assets/hero.svg" width="100%" alt="Patan Rajiya, web developer. I build small, useful web apps for everyday college and hostel problems."/>

<br/>

<a href="https://github.com/patanrajiya04-design?tab=repositories"><img alt="Repositories" src="https://img.shields.io/badge/Repositories-6d28d9?style=for-the-badge&logo=github&logoColor=white"/></a>
<a href="https://bunkmeter-teal.vercel.app"><img alt="Bunkmeter live" src="https://img.shields.io/badge/Bunkmeter-live-0f766e?style=for-the-badge"/></a>
<a href="https://hostelsplit-seven.vercel.app"><img alt="Hostelsplit live" src="https://img.shields.io/badge/Hostelsplit-live-0f766e?style=for-the-badge"/></a>
<a href="https://seniornotes-seven.vercel.app"><img alt="Seniornotes live" src="https://img.shields.io/badge/Seniornotes-live-0f766e?style=for-the-badge"/></a>

<sub><a href="#about">About</a> · <a href="#stack">Stack</a> · <a href="#projects">Projects</a> · <a href="#how">How it works</a></sub>

</div>

<a id="about"></a>

## About me

I like taking a problem people around me actually have and turning it into a web app they can open on their phone. My projects focus on clear screens, readable code and data that only the right people can change.

<div align="center">
<img src="assets/about.svg" width="100%" alt="3 apps deployed and live, 2 apps with Google sign-in, 3 projects with logic tests."/>
</div>

<a id="stack"></a>

## Tech stack

<div align="center">
<img src="assets/stack.svg" width="100%" alt="Frontend: JavaScript, React, HTML, CSS. Backend: Firebase Auth, Cloud Firestore, security rules. Tools: Vite, Git, GitHub, Vercel."/>
</div>

<a id="projects"></a>

## Projects

<div align="center">
<img src="assets/projects.svg" width="100%" alt="Bunkmeter: attendance planner. Hostelsplit: shared expense splitter. Seniornotes: interview experiences and subject tips."/>
</div>

| Project | What it does | Built with | Links |
|:--|:--|:--|:--|
| **Bunkmeter** | Shows how many classes you can skip, or must attend, to stay at 75%. Includes a "what if I skip" simulator. | HTML, CSS, JavaScript, localStorage | [Live](https://bunkmeter-teal.vercel.app) · [Code](https://github.com/patanrajiya04-design/bunkmeter) |
| **Hostelsplit** | Groups join with an invite code, add shared expenses and see who should pay whom. | React, Vite, Firebase | [Live](https://hostelsplit-seven.vercel.app) · [Code](https://github.com/patanrajiya04-design/hostelsplit) |
| **Seniornotes** | Searchable interview experiences and subject tips, filtered by company, branch and year. | React, Vite, Firebase | [Live](https://seniornotes-seven.vercel.app) · [Code](https://github.com/patanrajiya04-design/seniornotes) |

<a id="how"></a>

## How it works: one upvote per person

In Seniornotes, a vote and the vote count are saved together. The database rules reject one without the other.

```mermaid
flowchart LR
    A["Student taps upvote"] --> B["One batch write"]
    B --> C[("My vote record")]
    B --> D[("Note's count + 1")]
    C --> R{"Firestore rules:<br/>both changes, first time?"}
    D --> R
    R -->|yes| S["Saved"]
    R -->|no| X["Rejected"]
```

### Engineering highlights

| Area | What it does | Why it matters |
|:--|:--|:--|
| **Money maths** | Hostelsplit stores amounts as whole paise | Totals never drift by a rounding error |
| **Settling up** | The biggest debtor pays the biggest creditor until all balances are zero | A group of n people needs at most n − 1 payments |
| **Access rules** | Only group members can read a group's expenses | Private data stays private |
| **Fair voting** | One vote record per person per note | Counts cannot be inflated |
