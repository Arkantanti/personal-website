---
title: Lessons in research from my 3 months of SPAR
date: 12-20-2026
description: A retrospective after a 3-month research fellowship with SPAR in AI safety. I focus on habits and heuristics that helped me or would have helped if I had heard about them before.
---

I'm currently working on my [SPAR](https://sparai.org/) research [project](/projects/#spar-project) in AI control. The base SPAR fall fellowship has finished, but our project is still going, and we are on track to produce a blog post mid-January. So no content yet.

There were quite a lot of first times for me here. First-ever research project, real contribution to AI safety work, and proper mentor/team collaboration. And so I started with little experience in all of these and had a lot of opportunities to improve during the SPAR. And improve I did, I'd like to think!

I'm not finished with the project, but the steepness of the learning curve is behind me now, and I have a good deal of retrospective thoughts on what I did well, what I could have done better and what I didn't do at all. I'm sharing this in the hopes someone might benefit from it but also to entrench the ideas in my own head.

## Stay grounded

**Set a goal and a stopping threshold in advance.** SPAR lasted, and was always meant to last, 3 months. My job is not to solve AI safety, and it is easy to get carried away. Not that far, naturally, but more down-to-earth goals are still dangerous. In my case, I got sucked into a never-ending loop of red-teaming (successful strategies found) and blue-teaming (enhance the protocol) without setting a clear stopping threshold. Your work should be suited to the objective, and the objective to the timeframe. State the goal in advance; have regular self-assessment and change the plan if time is a problem.

**Specify the high-level objective.** So, going one level up: you should be grounded in the objective, and the objective should be grounded in AI safety. In what way is your research improving the state of AI safety? What risks is it addressing? Could this be a meaningful contribution? Fortunately, our mentor has done a good job designing the theory of change beforehand. I certainly will remember this in my future projects. Answer these questions in advance and re-answer them as the direction changes.

## Efficiency itself

Really the longest list of reflections since every bullet was a separate discovery. Given how valuable time is - both from a 3-month research program and from a short-timelines AI safety perspective - using it effectively is important. A perfect researcher is efficiency itself. Perhaps an accolade unobtainable for mortal humans, but I was well below the ceiling.

**Keep looking for new ways to use AI.** The main driver of my efficiency, and still underutilized, was AI. I've made meaningful progress with my agentic workflow (memory systems, background agents, access to experiment notes, ...), but it hasn't plateaued. It is a huge timesaver, and it can be used in all sorts of nonobvious ways. Continuously look for ways to use AI to speed up your work without a drop in quality. Also, steal solutions from others.

**Invest time into long-term optimization.** 
It might sometimes feel like a waste of time to set up a specific infrastructure for a project (e.g. a state-machine experiment harness with a watcher script). And sometimes it is. I, however, noticed myself drawing such conclusions too hastily. It often is a good long-term investment.

To close this section, here is a brief list of tools I have found useful (in practice and in theory) and have started or will start employing:

- (cross-model) multi-agent workflows
- experiment results and history database - easily accessible by both agents and you
- experiment watcher sending phone notifications on heartbeat updates
- standardized HTML artifact briefs - easy to share
- remote code box where agents can live at all times

## Empirical research

A domain, like all others, that requires experience to excel at. Apart from research taste, there is a broad category of good practices that help a lot.

**Stay on track.** 
Each experiment you do should attempt to answer a question you see as important on your path to the objective. This should be easy enough if you remember to verify this regularly. Stick to this rough strategy: ask a question -> design an experiment -> attempt to answer it.

**Write a research agenda in advance.** 
After coming up with an objective, it is also a good idea to decompose it into smaller goals you would like to accomplish. "What kind of results would provide evidence for the claims we would like to make?" This could also fit well with making a schedule outline to keep pace.

**Read related literature.** 
I find this to be a decent proxy for becoming a broadly better researcher. It can (1) give you valuable insight into your work, and (2) help you build intuition and field understanding, which (3) then improves your research taste. I have failed to really do so during this project, so I have yet to judge the value of this first-hand.

## Embrace collaboration

**Make good use of other people.** 
A team is an asset. In my case, both 1-on-1s with the mentor and weekly team meetings have been very valuable for feedback and discussions. On top of that, we were running coworking sessions and regular Slack updates. And yet I naturally came to prize this all only after a while, and there are some doubts whether I truly leveraged it fully. Both the time and the experience of other people are your resources in collaborative projects. You should use them.

**Work towards quality communication.** 
This should really be broken up into two dimensions: make your communication more understandable and make it easier for yourself to communicate. The former is easy as long as you remember about it. A question to ask there is "If I hadn't just spent 2 hours on this experiment, would I understand the summary?" Plots are also always better than text. The latter is more tricky, and I haven't developed a foolproof method yet. An idea I like is to keep human-written summaries of experiments that you post into Slack; it maintains clarity in the project memory and helps with some problems outlined in the Empirical Research section.

**Introduce order to meetings.** 
This was something our team was particularly struggling with at the beginning. Our meetings were regularly running overtime, and the presentations were often covering material not really relevant for discussion or comprehension. We were in the unfortunate spot that this was almost viable because of the small team size, so it took us some time to notice and adjust. A meeting agenda and focusing on discussion points instead of full reports are the way to go.
