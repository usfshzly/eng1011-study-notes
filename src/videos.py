"""Videos shown in a week's explanation, played in YouTube's own player (nothing is downloaded or re-hosted).

VIDEOS[(week, section heading in notes.py)] = [(YouTube ID, title, channel, start in seconds), ...]
Only add videos from the creator's own channel that allow embedding.
"""
VIDEOS = {
    (3, "Equilibrium of a rigid body"): [
        ("QCerFSLpkrI", "Sum of MOMENTS and Rigid Body Equilibrium in 13 Minutes! (Statics)", "Less Boring Lectures", 0),
    ],
    (4, "Method of joints"): [
        ("YbggTKAGlkQ", "Method of Joints – Truss Analysis Step by Step", "Mechanical Engineering Tutor", 0),
    ],
    (4, "Method of sections"): [
        ("Ar08XMnBYVM", "Truss Analysis - Method of Section | Step by Step Example", "Mechanical Engineering Tutor", 0),
    ],
}
