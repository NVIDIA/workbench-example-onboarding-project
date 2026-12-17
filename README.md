**Archived: NVIDIA AI Workbench is being discontinued.**

This repository is archived and will no longer receive updates or support. To continue using this project outside AI Workbench, follow the migration guidance below.

### Migration Instructions

**You can migrate your projects to containers you manage yourself.**
Use your project configuration to recreate the build and runtime with Docker or Podman.

**Your existing installation may continue working, but you will no longer receive updates or support.**
Future operating system or dependency changes may prevent it from working.

**Some features and workflows will stop working.**

- **Models, Brev and Open In** flows will stop working.
- **New installations, repairs and some project builds** will stop working as downloads and Workbench container images are removed.

> **Warning**
>
> **Complete any new installation or Podman setup before January 8, 2027.**
> Desktop App, CLI and Workbench Podman distribution downloads will be taken offline on that date.

#### Prepare Your Project

**Step One: Back up your project before uninstalling AI Workbench.**

- Copy the full project, including the hidden `.project` directory, uncommitted changes, ignored data and Git LFS content.
- Back up data in named volumes and host mounts separately.
- Keep secret values and agent login state in private storage. These may be stored outside the repository. Keep them out of Git, prompts and logs.

> **Warning**
>
> **On Windows, keep the `NVIDIA-Workbench` WSL distribution until your replacement works.**
> Check from PowerShell which distribution holds your project and container runtime.
> Your project may be in `NVIDIA-Workbench` rather than your default Ubuntu distribution.
> Copy projects, data and secrets before moving to another distribution. Removing `NVIDIA-Workbench` deletes its filesystem.

**Step Two: Inventory your project configuration.**
Use `.project/spec.yaml` to identify the base image, container user, GPU and shared-memory requirements, mounts, environment variables, secret names and apps.
See the [AI Workbench Project Specification](https://docs.nvidia.com/ai-workbench/reference/projects/spec).

**Review the files that define your build and startup behavior.**
Read the following files where present:

- `preBuild.bash`, `apt.txt`, `preLanguage.bash`, `requirements.txt` and `postBuild.bash`
- `onStart.bash` and `variables.env`
- The active Compose file

**You can use an AI coding agent to help map these files to a standalone setup.**
Review the generated configuration against your project's requirements.

#### Recreate Your Environment

**Step Three: Set up a container runtime you control.**
Start with the Docker or Podman setup you already use.
Check runtime access, CPU architecture and GPU compatibility on the destination.
For a fresh setup, follow the runtime's current installation instructions.
If you move to a new WSL distribution, configure runtime access there too; it does not inherit the old distribution's setup.

**Step Four: Recreate the build in a Dockerfile or Containerfile.**
Preserve the project's build order, package-manager environment, user permissions and base-image startup behavior.
Choose a compatible base image that will remain available after Workbench images are removed from NGC.
Test dependency and CUDA compatibility when changing images.

**Step Five: Recreate the runtime with scripts or Compose.**
Keep repeatable start and stop commands in your project.

- Mount the project at `/project` and restore the required data mounts.
- Pass environment variables and private secret files explicitly.
- Match GPU and shared-memory settings and preserve file ownership.
- Verify that stopping or replacing a container does not discard project data.

**Step Six: Reconnect each app and Compose service.**
Record how each app starts, stops, reports readiness and exposes its port.
Replace Workbench-provided variables and proxy prefixes with explicit values for your new setup.
Give Compose the environment variables and secrets it needs for variable interpolation.
Verify that JupyterLab, web apps and model services are ready to use after their containers start.

**Step Seven: Update your agent's instructions and configuration.**
Review `AGENTS.md`, `CLAUDE.md`, installed skills, hooks and startup scripts.
Replace directions to use the Desktop App, `nvwb` or Workbench-managed mounts with your new build, restart and Compose commands.
If you retain `.project/spec.yaml`, make sure your instructions explain that you now manage the container yourself.
Check private authentication storage, secret filtering and policy paths before reusing agent configuration.

#### Connect to Remote Environments

**Step Eight: Use NVIDIA Sync to connect to a remote Linux host.**
If you run your project remotely, add or import the host in Sync, then build and run the container on that host through its SSH connection.
Keep remote paths and secrets on the remote host.
Use Sync for IDE access and port tunnels. See the [NVIDIA Sync guide](https://docs.nvidia.com/sync/latest/index.html).

**Configure custom app scripts to start or reach the appropriate container or Compose service.**
Sync does not convert Workbench app definitions.

#### Verify Your Migration

**Step Nine: Test your replacement with AI Workbench stopped.**

- Test a fresh build, project start and stop, file writes, persistent data, secrets and each app.
- Test GPU access and remote reconnection where applicable.
- Check that your workflow uses no `nvwb` commands, Workbench services or retired image downloads.

**Remove old containers and the Workbench proxy only after your replacement works.**
Keep your backups until you have verified the migrated project and its data.

### Develop Utilities and an Agent Skill

**You can ask an agent to help recreate the Workbench workflows you use.**
Use this approach alongside the migration steps above, before removing your existing installation.
While your installation is still available, have the agent read the [CLI reference](https://docs.nvidia.com/ai-workbench/reference/user-interface/cli), explore `nvwb` command help and inspect your project's configuration.
Use your working installation to understand the build, runtime settings and app behavior that your replacement needs to preserve.

**Capture repeatable operations in small utilities you can review and test.**
Ask the agent to create scripts for the operations you need, such as checking runtime access, building the image, starting and stopping containers, or checking app readiness.
Have these utilities use Docker, Podman or Compose directly so they work independently of Workbench.
Give them clear exit codes and structured output that an agent can interpret, and keep secret values out of their output.

**Create a skill that explains how to use your utilities.**
A skill is a reusable set of instructions for your coding agent.
Keep the instructions in plain Markdown and document:

- When to run each utility and what inputs it needs
- How to interpret its output and diagnose failures
- Which project requirements to preserve, including mounts, permissions, GPU settings and app startup behavior
- How to verify the result with Workbench stopped

**Let the agent adapt the workflow while your utilities perform the repeatable steps.**
Test the utilities on your project before relying on the skill, and update your agent's project instructions to use them.

---

# NVIDIA AI Workbench Tutorial
An interactive web application that guides you through the features of NVIDIA AI Workbench. 
It's self-paced with hands-on exercises and step-by-step guidance for both basic and advanced workflows.

*Navigating the README*: [Prerequisites](#prerequisites) | [Description](#description) | [Features](#features) | [Tutorial Structure](#tutorial-structure) | [Get Started](#get-started) | [Development](#development) | [License](#license)

*Other Resources*: [:arrow_down: Download AI Workbench](https://www.nvidia.com/en-us/deep-learning-ai/solutions/data-science/workbench/) | [:books: User Guide](https://docs.nvidia.com/ai-workbench/user-guide/latest/overview/introduction.html) |[:open_file_folder: Other Projects](https://docs.nvidia.com/ai-workbench/user-guide/latest/quickstart/example-projects.html) | [:rotating_light: User Forum](https://forums.developer.nvidia.com/t/support-workbench-example-project-onboarding-project/329786)

## Prerequisites
 - NVIDIA AI Workbench installed on your system
 - 15 to 30 minutes of time

## Description
This tutorial application is built using Streamlit and provides an interactive learning experience for NVIDIA AI Workbench. It covers everything from basic project setup to advanced features like environment customization and container management. The tutorial is designed to be self-paced and includes validation checks to ensure proper understanding of each concept.

## Features
- Interactive step-by-step tutorials
- Real-time validation of completed tasks
- Progress tracking across sessions
- Multi-language support
- Comprehensive coverage from basics to advanced topics

## Tutorial Structure
The tutorial is organized into progressive sections:

### Basic Tutorials
1. Getting Started with AI Workbench
   - Creating your first project
   - Using JupyterLab
   - Basic Git operations
   
2. Environment Customization
   - Adding packages
   - Rebuilding environments
   - Testing new dependencies

3. Project Structure and Management
   - Understanding project components
   - Data persistence
   - Environment configuration

### Advanced Tutorials
1. Advanced Environment Configuration
2. Custom Container Usage
3. Advanced RAG Applications

## Get Started

1. Clone this project into the AI Workbench desktop app
2. From the project view, click the green **Open Tutorial** button in the top right
3. The browser will open the tutorial, follow along:
   - Start with the basic exercises
   - Complete each task in sequence
   - Verify your progress with built-in validation
   - Move to advanced topics when ready

## Development
This tutorial app uses a template-based system for content management:
- Python files (`*.py`) handle logic and interaction
- YAML files (`*.en_US.yaml`) contain tutorial content
- Test files ensure proper task completion

### Adding New Tutorials
1. Copy the template files:
   - `template.py` → `your_tutorial.py`
   - `template.en_US.yaml` → `your_tutorial.en_US.yaml`
2. Update the content in the YAML file
3. Implement necessary test functions
4. Update navigation links

## License
This project is licensed under the Apache License, Version 2.0. See the LICENSE file for details.

This project may utilize additional third-party open source software projects. Review the license terms of these open source projects before use. Third party components used as part of this project are subject to their separate legal notices or terms that accompany the components. You are responsible for confirming compliance with third-party component license terms and requirements.
