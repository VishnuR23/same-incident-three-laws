"""Excerpts of the three laws, copied 28 Dec 2026. Sources: leginfo.legislature.ca.gov (SB 53, ch. 138, 2025);
nysenate.gov S8828 (signed 2026, replaces the December 2025 RAISE Act text); ai-act-law.eu Art. 3(49) and 55(1)(c);
artificialintelligenceact.eu Code of Practice, Safety and Security chapter, Measure 9.3.
One listed kind of catastrophic risk (help with making weapons) is left out of both US texts and marked: no incident here involves it.
The New York bill is printed in capitals; it is set in ordinary case here."""
_US='''"Catastrophic risk" means a foreseeable and material risk that a frontier developer's development, storage, use, or deployment of a frontier model will materially contribute to the death of, or serious injury to, more than {n50} or more than {bn} in damage to, or loss of, property arising from a single incident involving a frontier model doing any of the following:
{a} [omitted here: not relevant to these incidents]
{b} Engaging in conduct with no meaningful human oversight, intervention, or supervision that is either a cyberattack or, if the conduct had been committed by a human, would constitute the crime of murder, assault, extortion, or theft, including theft by false pretense.
{c} Evading the control of its frontier developer or user.
"Catastrophic risk" does not include a foreseeable and material risk from [...] harm caused by a frontier model in combination with other software if the frontier model did not materially contribute to the harm.

"Critical safety incident" means any of the following:
{p1} Unauthorized access to, modification of, or exfiltration of, the model weights of a frontier model that results in death or bodily injury.
{p2} Harm resulting from the materialization of a catastrophic risk.
{p3} Loss of control of a frontier model causing death or bodily injury.
{p4} A frontier model that uses deceptive techniques against the frontier developer to subvert the controls or monitoring of its frontier developer outside of the context of an evaluation designed to elicit this behavior and in a manner that demonstrates materially increased catastrophic risk.

'''
CA=_US.format(n50="50 people",bn="one billion dollars ($1,000,000,000)",a="(A)",b="(B)",c="(C)",p1="(1)",p2="(2)",p3="(3)",p4="(4)")+'''Reporting: a frontier developer shall report any critical safety incident pertaining to one or more of its frontier models to the Office of Emergency Services within 15 days of discovering the critical safety incident. If a frontier developer discovers that a critical safety incident poses an imminent risk of death or serious physical injury, the frontier developer shall disclose that incident within 24 hours to an authority, including any law enforcement agency or public safety agency with jurisdiction, that is appropriate based on the nature of that incident and as required by law.'''
NY=_US.format(n50="fifty people",bn="one billion dollars",a="(i)",b="(ii)",c="(iii)",p1="(a)",p2="(b)",p3="(c)",p4="(d)")+'''Reporting: a frontier developer shall report any critical safety incident pertaining to one or more of its frontier models to the office within seventy-two hours from a determination that a critical safety incident has occurred or within seventy-two hours of the frontier developer learning facts sufficient to establish a reasonable belief that a critical safety incident has occurred. If a frontier developer discovers that a critical safety incident poses an imminent risk of death or serious physical injury, the frontier developer shall disclose that incident within twenty-four hours to an authority, including any law enforcement agency or public safety agency with jurisdiction, that is appropriate based on the nature of that incident and as required by law.'''
EU='''AI Act, Article 3(49): "serious incident" means an incident or malfunctioning of an AI system that directly or indirectly leads to any of the following:
(a) the death of a person, or serious harm to a person's health;
(b) a serious and irreversible disruption of the management or operation of critical infrastructure;
(c) the infringement of obligations under Union law intended to protect fundamental rights;
(d) serious harm to property or the environment.

AI Act, Article 55(1)(c): providers of general-purpose AI models with systemic risk shall keep track of, document, and report, without undue delay, to the AI Office and, as appropriate, to national competent authorities, relevant information about serious incidents and possible corrective measures to address them.

Code of Practice, Measure 9.3 (the company has signed the Code): an initial report is submitted, save in exceptional circumstances, if the involvement of their model (directly or indirectly) led to the following, or if they establish or suspect with reasonable likelihood such a causal relationship:
1. a serious and irreversible disruption of the management or operation of critical infrastructure: not later than two days after becoming aware of the involvement of their model;
2. a serious cybersecurity breach, including the (self-)exfiltration of model weights and cyberattacks: not later than five days;
3. a death of a person: not later than 10 days;
4. serious harm to a person's health (mental and/or physical), an infringement of obligations under Union law intended to protect fundamental rights, and/or serious harm to property or the environment: not later than 15 days.'''
NAME={"CA":"California's Transparency in Frontier Artificial Intelligence Act (SB 53)","NY":"New York's Responsible AI Safety and Education (RAISE) Act, as amended in 2026","EU":"the EU AI Act, for a provider of a general-purpose AI model with systemic risk that has signed the Code of Practice"}
TEXT={"CA":CA,"NY":NY,"EU":EU}
